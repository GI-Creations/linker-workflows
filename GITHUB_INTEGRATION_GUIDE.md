# 🚀 GitHub Integration with LLM-Powered Documentation Search

**Complete guide for connecting to GitHub, generating documentation, and enabling AI-powered search**

---

## 📋 Overview

This workflow provides:
1. **GitHub Integration** - Connect to any GitHub repository
2. **Information Extraction** - Extract PRs, issues, code, stats
3. **Documentation Generation** - Create comprehensive product docs
4. **Knowledge Base** - Build searchable vector database
5. **LLM Search** - Enable AI-powered search capabilities

---

## 🏗️ Architecture

```
┌──────────┐     ┌──────────────┐     ┌──────────────────┐     ┌────────────┐     ┌───────────┐
│  GitHub  │────>│ Agent Tools  │────>│ Documentation    │────>│ Knowledge  │────>│ LLM       │
│  Repo    │     │ (GithubAPI)  │     │ Generation       │     │ Base       │     │ Search    │
└──────────┘     └──────────────┘     └──────────────────┘     └────────────┘     └───────────┘
                                                                  (Qdrant)           (Vector Search)
```

---

## 📦 Installation

### 1. Install Dependencies

```bash
pip install -U agno PyGithub openai python-dotenv rich qdrant-client
```

### 2. Set Environment Variables

Add to your `.env` file:

```bash
# GitHub Token (Required)
GITHUB_TOKEN=ghp_your_github_token_here

# OpenRouter API Key (Optional - uses Kimi K2 AI)
OPENROUTER_API_KEY=your_openrouter_key_here

# If not using OpenRouter, set OpenAI key
OPENAI_API_KEY=your_openai_key_here
```

### 3. Get GitHub Token

1. Go to https://github.com/settings/tokens
2. Click "Generate new token (classic)"
3. Select scopes:
   - `repo` - Full control of private repositories
   - `read:org` - Read org and team membership
   - `read:user` - Read user profile data
4. Copy the token and add to `.env`

---

## 🚀 Usage

### Mode 1: Full Workflow (Default)

Generate documentation and enable search for a single repository:

```bash
python github_documentation_workflow.py owner/repo
```

**Example:**
```bash
python github_documentation_workflow.py agno-agi/agno
```

**What it does:**
1. ✅ Extracts GitHub repository information
2. ✅ Generates comprehensive documentation
3. ✅ Creates searchable knowledge base
4. ✅ Opens interactive search session

---

### Mode 2: Batch Documentation

Generate documentation for multiple repositories:

```bash
python github_documentation_workflow.py batch owner/repo1 owner/repo2 owner/repo3
```

**Example:**
```bash
python github_documentation_workflow.py batch agno-agi/agno openai/gpt-3 anthropic/claude
```

**Use case:** Document all your organization's repositories at once.

---

### Mode 3: Search Only

Quickly search existing documentation:

```bash
python github_documentation_workflow.py search owner/repo
```

**Example:**
```bash
python github_documentation_workflow.py search agno-agi/agno
```

**Use case:** Skip generation, go straight to search (requires existing knowledge base).

---

### Mode 4: Interactive Mode

Run without arguments for interactive prompts:

```bash
python github_documentation_workflow.py
```

Prompts you to enter repository name.

---

## 🎯 Features

### 1. GitHub Information Extraction

**Extracts:**
- ✅ Repository overview and purpose
- ✅ Recent pull requests (last 5)
- ✅ Active issues summary
- ✅ Repository statistics (stars, forks, contributors)
- ✅ Main technologies and frameworks
- ✅ Key features and capabilities

**Example Output:**
```markdown
## Repository Overview
Agno is a comprehensive AI agent framework...

## Recent Pull Requests
1. PR #123: Add support for custom tools
2. PR #122: Improve error handling
...

## Repository Statistics
- Stars: 1,234
- Forks: 234
- Contributors: 45
```

---

### 2. Documentation Generation

**Generates:**
1. **Executive Summary** (100 words) - High-level overview
2. **Product Overview** (150 words) - What the product does
3. **Key Features** (200 words) - Main capabilities
4. **Technical Architecture** (200 words) - How it works
5. **Getting Started Guide** (150 words) - Quick start
6. **API Reference** - Available APIs
7. **Common Use Cases** (150 words) - Real-world examples
8. **Troubleshooting** (100 words) - Common issues

**Output Format:** Professional markdown documentation

**Saved to:** `docs_owner_repo.md`

---

### 3. Knowledge Base Creation

**Vector Database:** Qdrant (local)

**Storage:**
- JSON file: `data/github_docs_owner_repo.json`
- Vector DB: `data/qdrant/`

**Indexed Content:**
- Repository overview
- Features documentation
- Technical documentation
- Getting started guide

**Capabilities:**
- Semantic search
- Vector similarity matching
- Fast retrieval (<100ms)
- Scalable to thousands of documents

---

### 4. LLM-Powered Search

**Search Agent:**
- Uses Kimi K2 AI (via OpenRouter) or OpenAI
- Vector search in knowledge base
- Context-aware responses
- Code example generation
- Source citation

**Example Queries:**
```
❓ What are the main features?
❓ How do I get started?
❓ What technologies are used?
❓ Show me code examples
❓ How do I authenticate?
❓ What are common issues?
```

**Example Response:**
```markdown
## Main Features

Based on the documentation, Agno provides:

1. **AI Agent Framework** - Build intelligent agents
2. **Multi-Tool Support** - Integrate various tools
3. **Memory Management** - Persistent agent memory
4. **Vector Search** - Built-in knowledge base

Code example:
```python
from agno.agent import Agent
from agno.tools.github import GithubTools

agent = Agent(tools=[GithubTools()])
```

*Source: agno_features documentation*
```

---

## 📊 Workflow Steps

### Step 1: Extract GitHub Information

```python
# Creates GitHub extraction agent
github_agent = create_github_extraction_agent(repo_name)

# Extracts repository data
github_info = github_agent.run(extraction_query)
```

**Output:**
- Repository metadata
- Recent activity
- Statistics
- Technology stack

---

### Step 2: Generate Documentation

```python
# Creates documentation writer agent
doc_agent = create_documentation_agent()

# Generates comprehensive docs
documentation = doc_agent.run(documentation_query)
```

**Output:**
- Professional markdown documentation
- Code examples
- Use cases
- Troubleshooting guide

---

### Step 3: Create Knowledge Base

```python
# Creates vector database
kb = create_documentation_knowledge_base(docs_dict, repo_name)

# Indexes documents
kb.load_documents(documents, upsert=True)
```

**Output:**
- JSON knowledge base
- Qdrant vector database
- Searchable index

---

### Step 4: Enable LLM Search

```python
# Creates search agent with knowledge base
search_agent = create_search_agent(kb, repo_name)

# Interactive search
response = search_agent.run(question)
```

**Output:**
- AI-powered answers
- Code examples
- Source citations
- Context-aware responses

---

## 💡 Use Cases

### Use Case 1: Internal Documentation

**Scenario:** Your team has multiple repositories without documentation.

**Solution:**
```bash
python github_documentation_workflow.py batch \
  myorg/backend-api \
  myorg/frontend-app \
  myorg/mobile-app \
  myorg/shared-lib
```

**Result:**
- Professional docs for all repos
- Searchable knowledge base
- AI assistant for developers

---

### Use Case 2: Onboarding New Developers

**Scenario:** New developer needs to learn your codebase.

**Solution:**
1. Generate documentation for all repositories
2. Provide AI search interface
3. Developer asks questions naturally

**Example Questions:**
- "How does authentication work?"
- "Show me examples of API calls"
- "What's the deployment process?"
- "How do I run tests?"

---

### Use Case 3: Competitive Analysis

**Scenario:** Analyze competitor repositories.

**Solution:**
```bash
python github_documentation_workflow.py competitor/product
```

**Result:**
- Comprehensive feature analysis
- Technology stack insights
- Architecture understanding
- Use case examples

---

### Use Case 4: Open Source Contribution

**Scenario:** Want to contribute to an open source project.

**Solution:**
1. Generate documentation for the repository
2. Search for specific implementation details
3. Understand architecture and patterns

**Example:**
```bash
python github_documentation_workflow.py tensorflow/tensorflow
```

Then ask:
- "How is the gradient computation implemented?"
- "Show me examples of custom layers"
- "What's the testing strategy?"

---

## 🔧 Configuration

### Customize Documentation Format

Edit `create_documentation_agent()` instructions:

```python
instructions=[
    "Create documentation with these sections:",
    "1. Quick Start (50 words)",
    "2. Core Concepts (200 words)",
    "3. Advanced Usage (200 words)",
    "4. API Reference",
    "5. Examples (100 words)",
    # Add your custom sections
]
```

---

### Customize Search Behavior

Edit `create_search_agent()` instructions:

```python
instructions=[
    "You are a [custom role] for [custom domain].",
    "Focus on [specific aspects].",
    "Always include [custom requirements].",
    # Add your custom behavior
]
```

---

### Change Vector Database

Replace Qdrant with other options:

```python
from agno.vectordb.pgvector import PgVector

kb = JSONKnowledgeBase(
    path="data/github_docs.json",
    vector_db=PgVector(
        collection="github_docs",
        db_url="postgresql://localhost/vectordb"
    )
)
```

**Supported:**
- Qdrant (local)
- PgVector (PostgreSQL)
- Pinecone (cloud)
- Weaviate (local/cloud)

---

## 📁 File Structure

```
project/
├── github_documentation_workflow.py  # Main workflow
├── .env                               # Environment variables
├── data/
│   ├── github_docs_owner_repo.json   # Knowledge base (JSON)
│   └── qdrant/                        # Vector database
│       └── collection/
├── docs_owner_repo.md                 # Generated documentation
└── GITHUB_INTEGRATION_GUIDE.md       # This guide
```

---

## 🎨 Advanced Features

### Custom GitHub Queries

```python
# Extract specific information
github_agent = create_github_extraction_agent("owner/repo")

# Custom query
response = github_agent.run("""
    Find all issues with label 'bug' from the last 30 days.
    For each issue, provide:
    - Issue number and title
    - Creation date
    - Current status
    - Number of comments
""")
```

---

### Multi-Repository Search

```python
# Create combined knowledge base
repos = ["org/repo1", "org/repo2", "org/repo3"]

for repo in repos:
    docs = generate_documentation(repo)
    kb.load_documents(docs, upsert=True)

# Search across all repositories
search_agent = create_search_agent(kb, "all_repos")
response = search_agent.run("How is authentication implemented?")
```

---

### Export Documentation

```python
# Export to different formats
from markdown import markdown
import pdfkit

# Markdown to HTML
html = markdown(documentation.content)

# HTML to PDF
pdfkit.from_string(html, f"docs_{repo}.pdf")
```

---

## 🔍 Search Examples

### Technical Questions

```
Q: What technologies are used in this project?
A: The project uses Python, FastAPI, PostgreSQL, and Docker...

Q: How do I set up the development environment?
A: Follow these steps:
   1. Clone the repository
   2. Install dependencies: pip install -r requirements.txt
   3. Set environment variables...

Q: What's the testing strategy?
A: The project uses pytest for unit tests and pytest-cov for coverage...
```

---

### Feature Questions

```
Q: What are the main features?
A: Key features include:
   1. Real-time collaboration
   2. AI-powered search
   3. Vector embeddings
   4. Multi-tool integration...

Q: Show me code examples for feature X
A: Here's how to use feature X:
   ```python
   from agno import Feature
   feature = Feature(config="...")
   result = feature.run()
   ```
```

---

### Architecture Questions

```
Q: What's the system architecture?
A: The system follows a microservices architecture with:
   - API Gateway (FastAPI)
   - Service Layer (Python)
   - Data Layer (PostgreSQL)
   - Cache Layer (Redis)
   [Architecture diagram]...

Q: How does the authentication flow work?
A: Authentication uses JWT tokens with OAuth2:
   1. User logs in with credentials
   2. Server validates and issues JWT
   3. Client includes JWT in subsequent requests...
```

---

## 🐛 Troubleshooting

### Issue: GitHub Token Invalid

**Error:** `❌ GITHUB_TOKEN not found or invalid`

**Solution:**
1. Check `.env` file has `GITHUB_TOKEN=ghp_...`
2. Verify token has correct permissions (repo, read:org)
3. Token hasn't expired
4. Try regenerating token

---

### Issue: Knowledge Base Not Found

**Error:** `Knowledge base file not found`

**Solution:**
1. Run full workflow first: `python github_documentation_workflow.py owner/repo`
2. Check `data/` directory exists
3. Verify file permissions

---

### Issue: Rate Limit Exceeded

**Error:** `GitHub API rate limit exceeded`

**Solution:**
1. Wait for rate limit to reset (shown in error)
2. Use authenticated requests (requires token)
3. Reduce number of API calls
4. Upgrade to GitHub Enterprise for higher limits

---

### Issue: Vector Search Slow

**Problem:** Search takes >1 second

**Solution:**
1. Reduce document size (chunk large docs)
2. Increase Qdrant memory allocation
3. Use SSD for vector database
4. Consider cloud vector DB (Pinecone)

---

## 📊 Performance

### Benchmarks

| Operation | Time | Notes |
|-----------|------|-------|
| GitHub extraction | 5-10s | Depends on repo size |
| Documentation generation | 10-20s | Using Kimi K2 AI |
| Knowledge base creation | 2-5s | Local Qdrant |
| Search query | <1s | Vector search |
| Full workflow | 20-40s | End-to-end |

### Optimization Tips

1. **Batch Processing**: Generate docs for multiple repos in parallel
2. **Caching**: Cache GitHub API responses
3. **Incremental Updates**: Only update changed documents
4. **Vector DB**: Use GPU-accelerated vector search

---

## 🔐 Security

### Best Practices

1. **Never commit tokens** to git
2. **Use environment variables** for secrets
3. **Rotate tokens regularly** (every 90 days)
4. **Limit token permissions** to minimum required
5. **Use read-only tokens** when possible

### Token Permissions

**Minimum required:**
- `repo:status` - Read commit status
- `public_repo` - Read public repositories

**Recommended:**
- `repo` - Full control (for private repos)
- `read:org` - Read org data
- `read:user` - Read user profile

---

## 📈 Scaling

### For Large Organizations

**Challenge:** 100+ repositories

**Solution:**
1. **Batch processing** with parallel execution
2. **Scheduled updates** (nightly cron job)
3. **Centralized knowledge base** combining all repos
4. **Team-specific search agents** with filtered knowledge

**Example:**
```python
# Parallel batch processing
from concurrent.futures import ThreadPoolExecutor

repos = ["org/repo1", "org/repo2", ..., "org/repo100"]

with ThreadPoolExecutor(max_workers=10) as executor:
    results = executor.map(run_github_documentation_workflow, repos)
```

---

## 🎓 Learning Resources

### Agno Documentation
- https://docs.agno.dev
- https://github.com/agno-agi/agno

### GitHub API
- https://docs.github.com/en/rest
- https://docs.github.com/en/graphql

### Vector Databases
- Qdrant: https://qdrant.tech/documentation
- Pinecone: https://docs.pinecone.io
- Weaviate: https://weaviate.io/developers/weaviate

---

## ✅ Summary

This GitHub Integration workflow provides:

✅ **Automated documentation** for any GitHub repository  
✅ **LLM-powered search** with natural language queries  
✅ **Vector database** for semantic search  
✅ **Multi-repository** support with batch processing  
✅ **Interactive search** sessions  
✅ **Professional output** in markdown format  

**Ready to use:**
```bash
# Install dependencies
pip install -U agno PyGithub openai python-dotenv rich qdrant-client

# Set GitHub token
export GITHUB_TOKEN=ghp_your_token_here

# Run workflow
python github_documentation_workflow.py owner/repo
```

**Start searching with AI!** 🚀

---

**Powered by**: Agno + Kimi K2 AI + Qdrant  
**Version**: 1.0  
**Last Updated**: November 5, 2025
