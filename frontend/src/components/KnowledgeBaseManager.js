import React, { useState } from 'react';
import './KnowledgeBaseManager.css';

function KnowledgeBaseManager({ onBack }) {
  const [knowledgeBases] = useState([
    {
      id: 'research_papers',
      name: 'Research Papers',
      description: 'Academic papers and research documents',
      path: './papers',
      fileCount: 150,
      status: 'active'
    },
    {
      id: 'financial_docs',
      name: 'Financial Documents',
      description: 'Company financials, reports, and statements',
      path: './financial_documents',
      fileCount: 45,
      status: 'active'
    },
    {
      id: 'pitch_decks',
      name: 'Pitch Decks',
      description: 'Startup pitch decks and presentations',
      path: './pitch_decks',
      fileCount: 23,
      status: 'active'
    },
    {
      id: 'resumes',
      name: 'Resumes',
      description: 'Candidate resumes and CVs',
      path: './resumes',
      fileCount: 78,
      status: 'active'
    }
  ]);

  const [showCreateForm, setShowCreateForm] = useState(false);
  const [newKB, setNewKB] = useState({
    name: '',
    description: '',
    path: ''
  });

  const handleCreateKB = (e) => {
    e.preventDefault();
    // This would typically call an API endpoint
    alert(`Knowledge Base "${newKB.name}" would be created at path: ${newKB.path}\n\nNote: This is a UI demonstration. Backend integration needed.`);
    setShowCreateForm(false);
    setNewKB({ name: '', description: '', path: '' });
  };

  return (
    <div className="kb-manager">
      <div className="kb-header">
        <div>
          <h2>📚 Knowledge Base Manager</h2>
          <p>Manage your knowledge bases for workflow integration</p>
        </div>
        <button
          className="btn-primary"
          onClick={() => setShowCreateForm(!showCreateForm)}
        >
          {showCreateForm ? '✕ Cancel' : '+ Create New'}
        </button>
      </div>

      {showCreateForm && (
        <div className="kb-create-form">
          <h3>Create New Knowledge Base</h3>
          <form onSubmit={handleCreateKB}>
            <div className="form-group">
              <label>Name *</label>
              <input
                type="text"
                value={newKB.name}
                onChange={(e) => setNewKB({ ...newKB, name: e.target.value })}
                placeholder="e.g., Product Documentation"
                required
              />
            </div>

            <div className="form-group">
              <label>Description *</label>
              <textarea
                value={newKB.description}
                onChange={(e) => setNewKB({ ...newKB, description: e.target.value })}
                placeholder="Brief description of this knowledge base"
                rows="3"
                required
              />
            </div>

            <div className="form-group">
              <label>Directory Path *</label>
              <input
                type="text"
                value={newKB.path}
                onChange={(e) => setNewKB({ ...newKB, path: e.target.value })}
                placeholder="e.g., ./my_documents"
                required
              />
              <small>Path relative to project root where documents are stored</small>
            </div>

            <div className="form-actions">
              <button type="submit" className="btn-success">
                ✅ Create Knowledge Base
              </button>
              <button
                type="button"
                className="btn-secondary"
                onClick={() => setShowCreateForm(false)}
              >
                Cancel
              </button>
            </div>
          </form>
        </div>
      )}

      <div className="kb-list">
        <h3>Existing Knowledge Bases</h3>
        <div className="kb-grid">
          {knowledgeBases.map((kb) => (
            <div key={kb.id} className="kb-card">
              <div className="kb-card-header">
                <div className="kb-icon">📁</div>
                <div className="kb-status">
                  <span className={`status-dot ${kb.status}`}></span>
                  {kb.status}
                </div>
              </div>

              <div className="kb-card-body">
                <h4>{kb.name}</h4>
                <p>{kb.description}</p>
                <div className="kb-meta">
                  <span className="kb-path">📂 {kb.path}</span>
                  <span className="kb-count">📄 {kb.fileCount} files</span>
                </div>
              </div>

              <div className="kb-card-actions">
                <button className="btn-small btn-secondary">
                  👁️ View
                </button>
                <button className="btn-small btn-secondary">
                  📝 Edit
                </button>
                <button className="btn-small btn-secondary">
                  ➕ Add Files
                </button>
              </div>
            </div>
          ))}
        </div>
      </div>

      <div className="kb-instructions">
        <h3>ℹ️ How Knowledge Bases Work</h3>
        <div className="instruction-grid">
          <div className="instruction">
            <span className="instruction-icon">1️⃣</span>
            <div>
              <h4>Create a Knowledge Base</h4>
              <p>Define a directory where your documents are stored. The system will index all files in this location.</p>
            </div>
          </div>

          <div className="instruction">
            <span className="instruction-icon">2️⃣</span>
            <div>
              <h4>Add Documents</h4>
              <p>Place your PDFs, text files, or other documents in the knowledge base directory.</p>
            </div>
          </div>

          <div className="instruction">
            <span className="instruction-icon">3️⃣</span>
            <div>
              <h4>Use in Workflows</h4>
              <p>Workflows will automatically access relevant documents from knowledge bases to provide context-aware results.</p>
            </div>
          </div>

          <div className="instruction">
            <span className="instruction-icon">4️⃣</span>
            <div>
              <h4>Transparent Access</h4>
              <p>During workflow execution, you'll see exactly which documents are being accessed and how they're being used.</p>
            </div>
          </div>
        </div>
      </div>

      <div className="kb-supported-formats">
        <h3>📄 Supported File Formats</h3>
        <div className="format-tags">
          <span className="format-tag">PDF</span>
          <span className="format-tag">TXT</span>
          <span className="format-tag">MD</span>
          <span className="format-tag">DOCX</span>
          <span className="format-tag">CSV</span>
          <span className="format-tag">JSON</span>
        </div>
      </div>
    </div>
  );
}

export default KnowledgeBaseManager;
