import React, { useState, useEffect, useRef } from 'react';
import axios from 'axios';
import './Terminal.css';

const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:8001';

function Terminal({ workflow, onBack }) {
  const [logs, setLogs] = useState([]);
  const [status, setStatus] = useState('idle'); // idle, running, completed, failed, needs_input
  const [progress, setProgress] = useState(0);
  const [runId, setRunId] = useState(null);
  const [userInput, setUserInput] = useState('');
  const [prompt, setPrompt] = useState('');
  const [startTime, setStartTime] = useState(null);
  const [endTime, setEndTime] = useState(null);

  const terminalRef = useRef(null);
  const pollIntervalRef = useRef(null);
  const shouldAutoScroll = useRef(true);

  // Auto-scroll to bottom
  useEffect(() => {
    if (shouldAutoScroll.current && terminalRef.current) {
      terminalRef.current.scrollTop = terminalRef.current.scrollHeight;
    }
  }, [logs]);

  // Handle scroll to detect manual scroll
  const handleScroll = () => {
    if (!terminalRef.current) return;
    const { scrollTop, scrollHeight, clientHeight } = terminalRef.current;
    const isNearBottom = scrollHeight - scrollTop - clientHeight < 50;
    shouldAutoScroll.current = isNearBottom;
  };

  // Add log entry
  const addLog = (text, type = 'info') => {
    const timestamp = new Date().toLocaleTimeString();
    setLogs(prev => [...prev, { text, type, timestamp }]);
  };

  // Start workflow execution
  const startWorkflow = async () => {
    try {
      setStatus('running');
      setStartTime(new Date());
      setLogs([]);
      addLog(`Starting workflow: ${workflow.name}`, 'header');
      addLog('Initializing...', 'system');

      const response = await axios.post(`${API_URL}/api/workflows/run`, {
        workflow_id: workflow.workflow_id,
        parameters: {}
      });

      const newRunId = response.data.run_id;
      setRunId(newRunId);

      addLog(`Run ID: ${newRunId}`, 'system');
      addLog('Workflow started successfully', 'success');
      addLog('=' .repeat(70), 'separator');

      // Start polling for status
      pollWorkflowStatus(newRunId);
    } catch (error) {
      setStatus('failed');
      addLog(`Failed to start workflow: ${error.response?.data?.detail || error.message}`, 'error');
    }
  };

  // Poll workflow status
  const pollWorkflowStatus = async (id) => {
    let lastLogIndex = 0;

    pollIntervalRef.current = setInterval(async () => {
      try {
        const response = await axios.get(`${API_URL}/api/workflows/status/${id}`);
        const data = response.data;

        // Update progress
        setProgress(data.progress || 0);

        // Add new logs
        if (data.execution_log && data.execution_log.length > lastLogIndex) {
          const newLogs = data.execution_log.slice(lastLogIndex);
          newLogs.forEach(log => {
            if (log.trim()) {
              // Detect log type based on content
              let logType = 'log';
              if (log.includes('ERROR') || log.includes('Failed') || log.includes('❌')) {
                logType = 'error';
              } else if (log.includes('SUCCESS') || log.includes('✅') || log.includes('completed')) {
                logType = 'success';
              } else if (log.includes('WARNING') || log.includes('⚠️')) {
                logType = 'warning';
              } else if (log.includes('STAGE') || log.includes('===') || log.includes('---')) {
                logType = 'header';
              }
              addLog(log, logType);
            }
          });
          lastLogIndex = data.execution_log.length;
        }

        // Check status changes
        if (data.status === 'completed') {
          clearInterval(pollIntervalRef.current);
          setStatus('completed');
          setEndTime(new Date());
          setProgress(100);
          addLog('=' .repeat(70), 'separator');
          addLog('Workflow completed successfully! 🎉', 'success');

          if (data.result?.summary) {
            addLog('', 'log');
            addLog('SUMMARY:', 'header');
            addLog(data.result.summary, 'log');
          }
        } else if (data.status === 'failed') {
          clearInterval(pollIntervalRef.current);
          setStatus('failed');
          setEndTime(new Date());
          addLog('=' .repeat(70), 'separator');
          addLog(`Workflow failed: ${data.error || 'Unknown error'}`, 'error');
        } else if (data.status === 'needs_input') {
          clearInterval(pollIntervalRef.current);
          setStatus('needs_input');
          setPrompt(data.prompt || 'Workflow needs your input to continue');
          addLog('=' .repeat(70), 'separator');
          addLog('⏸️  WORKFLOW PAUSED - USER INPUT REQUIRED', 'warning');
          addLog(data.prompt || 'Please provide input to continue', 'warning');
        }
      } catch (error) {
        console.error('Polling error:', error);
        clearInterval(pollIntervalRef.current);
        setStatus('failed');
        addLog('Lost connection to workflow backend', 'error');
      }
    }, 2000);
  };

  // Handle user input submission
  const handleUserInputSubmit = async () => {
    if (!userInput.trim() || !runId) return;

    try {
      addLog('=' .repeat(70), 'separator');
      addLog(`User Response: ${userInput}`, 'input');
      addLog('Resuming workflow execution...', 'system');

      await axios.post(`${API_URL}/api/workflows/${runId}/input`, {
        input: userInput
      });

      setUserInput('');
      setStatus('running');
      setPrompt('');

      // Resume polling
      pollWorkflowStatus(runId);
    } catch (error) {
      addLog(`Failed to send input: ${error.response?.data?.detail || error.message}`, 'error');
    }
  };

  // Cleanup on unmount
  useEffect(() => {
    return () => {
      if (pollIntervalRef.current) {
        clearInterval(pollIntervalRef.current);
      }
    };
  }, []);

  // Format duration
  const formatDuration = (start, end) => {
    if (!start) return '';
    const duration = Math.floor(((end || new Date()) - start) / 1000);
    const minutes = Math.floor(duration / 60);
    const seconds = duration % 60;
    return minutes > 0 ? `${minutes}m ${seconds}s` : `${seconds}s`;
  };

  return (
    <div className="terminal-container">
      {/* Header */}
      <div className="terminal-header">
        <div className="terminal-title">
          <span className="terminal-icon">{workflow.icon}</span>
          <div>
            <h2>{workflow.name}</h2>
            <p>{workflow.description}</p>
          </div>
        </div>
        <div className="terminal-controls">
          {status === 'idle' && (
            <button className="btn-success" onClick={startWorkflow}>
              ▶️ Start Execution
            </button>
          )}
          {status === 'running' && (
            <div className="status-badge status-running">
              <span className="pulse">●</span> Running
            </div>
          )}
          {status === 'completed' && (
            <div className="status-badge status-completed">
              ✅ Completed
            </div>
          )}
          {status === 'failed' && (
            <div className="status-badge status-failed">
              ❌ Failed
            </div>
          )}
          {status === 'needs_input' && (
            <div className="status-badge status-paused">
              ⏸️ Paused
            </div>
          )}
        </div>
      </div>

      {/* Progress Bar */}
      {status !== 'idle' && (
        <div className="progress-container">
          <div className="progress-bar">
            <div
              className={`progress-fill ${status === 'running' ? 'progress-animated' : ''}`}
              style={{ width: `${progress}%` }}
            ></div>
          </div>
          <div className="progress-info">
            <span>{progress}% Complete</span>
            {startTime && (
              <span>Duration: {formatDuration(startTime, endTime)}</span>
            )}
          </div>
        </div>
      )}

      {/* Terminal Output */}
      <div
        className="terminal-output"
        ref={terminalRef}
        onScroll={handleScroll}
      >
        {status === 'idle' ? (
          <div className="terminal-welcome">
            <p>🚀 Ready to execute <strong>{workflow.name}</strong></p>
            <p>Click "Start Execution" to begin. All processes will be displayed here in real-time.</p>
            <div className="terminal-features">
              <div className="feature">
                <span className="feature-icon">📊</span>
                <span>Real-time logs</span>
              </div>
              <div className="feature">
                <span className="feature-icon">👤</span>
                <span>Human approval</span>
              </div>
              <div className="feature">
                <span className="feature-icon">🔍</span>
                <span>Full transparency</span>
              </div>
            </div>
          </div>
        ) : (
          logs.map((log, index) => (
            <div key={index} className={`terminal-line terminal-${log.type}`}>
              <span className="terminal-timestamp">[{log.timestamp}]</span>
              <span className="terminal-text">{log.text}</span>
            </div>
          ))
        )}
      </div>

      {/* User Input Area */}
      {status === 'needs_input' && (
        <div className="input-container">
          <div className="input-prompt">
            <span className="input-icon">❓</span>
            <p>{prompt}</p>
          </div>
          <div className="input-controls">
            <input
              type="text"
              value={userInput}
              onChange={(e) => setUserInput(e.target.value)}
              onKeyPress={(e) => e.key === 'Enter' && handleUserInputSubmit()}
              placeholder="Type your response..."
              autoFocus
            />
            <button className="btn-success" onClick={handleUserInputSubmit}>
              ✅ Submit
            </button>
            <button
              className="btn-warning"
              onClick={() => {
                setUserInput('yes');
                setTimeout(handleUserInputSubmit, 100);
              }}
            >
              Yes
            </button>
            <button
              className="btn-danger"
              onClick={() => {
                setUserInput('no');
                setTimeout(handleUserInputSubmit, 100);
              }}
            >
              No
            </button>
          </div>
        </div>
      )}

      {/* Action Buttons */}
      <div className="terminal-footer">
        <button className="btn-secondary" onClick={onBack}>
          ← Back to Workflows
        </button>
        {(status === 'completed' || status === 'failed') && (
          <button className="btn-primary" onClick={startWorkflow}>
            🔄 Run Again
          </button>
        )}
      </div>
    </div>
  );
}

export default Terminal;
