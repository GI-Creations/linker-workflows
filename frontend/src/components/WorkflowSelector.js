import React from 'react';
import './WorkflowSelector.css';

const WORKFLOWS = [
  {
    id: '1',
    workflow_id: 'research_assistant',
    name: 'Research Assistant',
    description: 'AI-powered research with knowledge base integration',
    category: 'Research',
    icon: '🔬',
    color: '#00d9ff'
  },
  {
    id: '2',
    workflow_id: 'financial_analyzer',
    name: 'Financial Analyzer',
    description: 'Analyze financial documents and generate investment insights',
    category: 'Finance',
    icon: '💰',
    color: '#00ff88'
  },
  {
    id: '3',
    workflow_id: 'pitch_deck_analyzer',
    name: 'Pitch Deck Analyzer',
    description: 'Review startup pitch decks and provide detailed feedback',
    category: 'Analysis',
    icon: '📊',
    color: '#ff8844'
  },
  {
    id: '4',
    workflow_id: 'hr_resume_screener',
    name: 'HR Resume Screener',
    description: 'Screen and rank resumes based on job requirements',
    category: 'HR',
    icon: '📋',
    color: '#ff44aa'
  },
  {
    id: '5',
    workflow_id: 'podcast_creator',
    name: 'Podcast Creator',
    description: 'Generate engaging podcast scripts and audio',
    category: 'Content',
    icon: '🎙️',
    color: '#aa44ff'
  },
  {
    id: '6',
    workflow_id: 'sector_analyzer',
    name: 'Sector Analyzer',
    description: 'Deep dive sector analysis comparing multiple companies',
    category: 'Finance',
    icon: '📈',
    color: '#ffbb00'
  },
  {
    id: '7',
    workflow_id: 'prd_automation',
    name: 'PRD Automation',
    description: 'Generate Product Requirement Documents from user stories',
    category: 'Product',
    icon: '📝',
    color: '#4488ff'
  }
];

function WorkflowSelector({ onSelectWorkflow }) {
  return (
    <div className="workflow-selector">
      <div className="selector-header">
        <h2>🚀 Available Workflows</h2>
        <p>Select a workflow to begin execution. All processes will be displayed in real-time.</p>
      </div>

      <div className="workflows-grid">
        {WORKFLOWS.map((workflow) => (
          <div
            key={workflow.id}
            className="workflow-card"
            onClick={() => onSelectWorkflow(workflow)}
            style={{ '--card-color': workflow.color }}
          >
            <div className="workflow-icon" style={{ color: workflow.color }}>
              {workflow.icon}
            </div>
            <div className="workflow-info">
              <h3>{workflow.name}</h3>
              <p className="workflow-category">{workflow.category}</p>
              <p className="workflow-description">{workflow.description}</p>
            </div>
            <div className="workflow-action">
              <span>Execute →</span>
            </div>
          </div>
        ))}
      </div>

      <div className="info-panel">
        <h3>ℹ️ How It Works</h3>
        <ul>
          <li>✅ <strong>Real-time Logs:</strong> See every step as it happens</li>
          <li>✅ <strong>Human Approval:</strong> Workflows pause for your confirmation when needed</li>
          <li>✅ <strong>Transparent Process:</strong> All API calls, file operations, and decisions are visible</li>
          <li>✅ <strong>Knowledge Integration:</strong> Connect to your knowledge bases for enhanced results</li>
        </ul>
      </div>
    </div>
  );
}

export default WorkflowSelector;
