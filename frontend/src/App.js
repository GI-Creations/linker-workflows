import React, { useState } from 'react';
import './App.css';
import WorkflowSelector from './components/WorkflowSelector';
import Terminal from './components/Terminal';
import KnowledgeBaseManager from './components/KnowledgeBaseManager';

function App() {
  const [currentView, setCurrentView] = useState('workflows'); // 'workflows', 'terminal', 'knowledge'
  const [selectedWorkflow, setSelectedWorkflow] = useState(null);

  const handleWorkflowSelect = (workflow) => {
    setSelectedWorkflow(workflow);
    setCurrentView('terminal');
  };

  const handleBackToWorkflows = () => {
    setCurrentView('workflows');
    setSelectedWorkflow(null);
  };

  const handleManageKnowledge = () => {
    setCurrentView('knowledge');
  };

  return (
    <div className="App">
      <header className="App-header">
        <div className="header-content">
          <h1>⚡ LINKER WORKFLOWS</h1>
          <p className="header-subtitle">Transparent AI Workflow Execution System</p>
        </div>
        <div className="header-actions">
          {currentView !== 'workflows' && (
            <button className="btn-secondary" onClick={handleBackToWorkflows}>
              ← Back to Workflows
            </button>
          )}
          {currentView === 'workflows' && (
            <button className="btn-secondary" onClick={handleManageKnowledge}>
              📚 Knowledge Bases
            </button>
          )}
          {currentView === 'knowledge' && (
            <button className="btn-secondary" onClick={() => setCurrentView('workflows')}>
              🔄 Workflows
            </button>
          )}
        </div>
      </header>

      <main className="App-main">
        {currentView === 'workflows' && (
          <WorkflowSelector onSelectWorkflow={handleWorkflowSelect} />
        )}

        {currentView === 'terminal' && selectedWorkflow && (
          <Terminal
            workflow={selectedWorkflow}
            onBack={handleBackToWorkflows}
          />
        )}

        {currentView === 'knowledge' && (
          <KnowledgeBaseManager onBack={() => setCurrentView('workflows')} />
        )}
      </main>

      <footer className="App-footer">
        <p>💡 All processes are transparent • Real-time execution logs • Human-in-the-loop approvals</p>
      </footer>
    </div>
  );
}

export default App;
