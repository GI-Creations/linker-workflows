# ⚡ GitHub Integration - Quick Start

**Get started in 3 minutes**

---

## 🚀 Quick Setup

### 1. Install Dependencies (30 seconds)

```bash
pip install -U agno PyGithub openai python-dotenv rich qdrant-client
```

or

```bash
pip install -r requirements_github.txt
```

### 2. Verify GitHub Token (Already Set!)

Your `.env` file already contains:
```bash
GITHUB_TOKEN=your_github_token_here
```

✅ You're ready to go!

---

## 🎯 Usage

### Option 1: Full Workflow (Recommended)

Generate documentation + enable search:

```bash
python github_documentation_workflow.py agno-agi/agno
```

**What happens:**
1. ✅ Extracts GitHub info (PRs, issues, stats)
2. ✅ Generates 900+ word documentation
3. ✅ Creates searchable knowledge base
4. ✅ Opens interactive AI search

**Time:** 30-40 seconds

---

### Option 2: Batch Multiple Repos

```bash
python github_documentation_workflow.py batch agno-agi/agno openai/openai-python anthropic/anthropic-sdk-python
```

Generates docs for all repos at once.

---

### Option 3: Search Only (Fast)

```bash
python github_documentation_workflow.py search agno-agi/agno
```

Skip generation, go straight to search (requires existing knowledge base).

---

## 💬 Search Examples

Once in search mode, ask questions like:

```
❓ What are the main features?
❓ How do I get started?
❓ Show me code examples
❓ What technologies are used?
❓ How does authentication work?
❓ What are common issues?
```

**AI will:**
- Search the documentation
- Provide detailed answers
- Include code examples
- Cite sources

---

## 📊 Example Output

### GitHub Extraction
```markdown
## Repository Overview
Agno is a comprehensive AI agent framework for building intelligent agents...

## Recent Pull Requests
1. PR #123: Add support for custom tools
2. PR #122: Improve error handling
...

## Statistics
- Stars: 1,234
- Forks: 234
- Contributors: 45
```

### Generated Documentation
```markdown
# Agno Framework - Product Documentation

## Executive Summary
Agno is a powerful AI agent framework that enables developers to build...

## Key Features
1. **Multi-Agent Support** - Create and orchestrate multiple agents
2. **Tool Integration** - Connect to GitHub, Slack, Linear, etc.
3. **Knowledge Base** - Built-in vector search capabilities
...

## Getting Started
```python
from agno.agent import Agent
from agno.tools.github import GithubTools

agent = Agent(tools=[GithubTools()])
agent.print_response("List open PRs in agno-agi/agno")
```
```

### AI Search Response
```
Q: How do I create an AI agent?

A: To create an AI agent with Agno, follow these steps:

1. Import the Agent class:
```python
from agno.agent import Agent
from agno.models.openai import OpenAIChat
```

2. Create an agent with instructions:
```python
agent = Agent(
    name="My Assistant",
    model=OpenAIChat(id="gpt-4"),
    instructions=["You are a helpful assistant"],
    markdown=True
)
```

3. Run the agent:
```python
response = agent.run("Help me with...")
print(response.content)
```

*Source: agno_getting_started documentation*
```

---

## 🎨 10 Ready-to-Use Examples

Run examples with:
```bash
python github_integration_examples.py <number>
```

**Examples:**
1. Single Repository Documentation
2. Batch Multiple Repositories
3. Quick Search Mode
4. Custom GitHub Extraction
5. Programmatic Documentation
6. Multi-Repository Search
7. Export to PDF
8. Scheduled Nightly Updates
9. Custom Search Agent (Security-focused)
10. Compare Multiple Repositories

**Run all:**
```bash
python github_integration_examples.py all
```

---

## 📁 Files Created

After running the workflow:

```
project/
├── github_documentation_workflow.py     # Main workflow ✅
├── github_integration_examples.py       # 10 examples ✅
├── GITHUB_INTEGRATION_GUIDE.md          # Full guide ✅
├── GITHUB_QUICKSTART.md                 # This file ✅
├── requirements_github.txt              # Dependencies ✅
├── docs_agno-agi_agno.md               # Generated docs
├── data/
│   ├── github_docs_agno-agi_agno.json  # Knowledge base
│   └── qdrant/                          # Vector DB
└── .env                                 # ✅ GitHub token set
```

---

## 🔥 Popular Use Cases

### 1. Team Onboarding
```bash
# Document all your org's repos
python github_documentation_workflow.py batch \
  myorg/backend \
  myorg/frontend \
  myorg/mobile \
  myorg/shared-lib
```

New developers can search: "How does auth work?" and get instant answers.

---

### 2. Competitive Analysis
```bash
python github_documentation_workflow.py competitor/product
```

Then ask: "What features do they have?" "What's their tech stack?"

---

### 3. Open Source Contribution
```bash
python github_documentation_workflow.py tensorflow/tensorflow
```

Then ask: "How do I contribute?" "What's the architecture?"

---

### 4. Documentation Gap Analysis
```bash
python github_integration_examples.py 10  # Compare repos
```

Compare your repo against competitors.

---

## ⚡ Pro Tips

### Tip 1: Use Default Repo
Edit line 18 in `github_documentation_workflow.py`:
```python
DEFAULT_REPO = "your-org/your-main-repo"  # Set your default
```

Then just run:
```bash
python github_documentation_workflow.py
```

---

### Tip 2: Search Without Regenerating
```bash
python github_documentation_workflow.py search agno-agi/agno
```

Instant search if you already have docs.

---

### Tip 3: Customize Documentation Sections
Edit `create_documentation_agent()` instructions (line 86):
```python
instructions=[
    "Create documentation with:",
    "1. Your Custom Section",
    "2. Another Section",
    # Add your sections
]
```

---

### Tip 4: Add to CI/CD
```yaml
# .github/workflows/docs-update.yml
name: Update Docs
on:
  schedule:
    - cron: '0 2 * * *'  # 2 AM daily
jobs:
  update:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Generate docs
        run: |
          pip install -r requirements_github.txt
          python github_documentation_workflow.py ${{ github.repository }}
```

---

## 🐛 Troubleshooting

### Issue: "GITHUB_TOKEN not found"
✅ **Already solved!** Your token is in `.env`

### Issue: "Rate limit exceeded"
Wait 1 hour or use authenticated token (already set).

### Issue: "Knowledge base not found"
Run full workflow first:
```bash
python github_documentation_workflow.py agno-agi/agno
```

### Issue: "Import error"
Install dependencies:
```bash
pip install -r requirements_github.txt
```

---

## 📚 Next Steps

### 1. Try it now!
```bash
python github_documentation_workflow.py agno-agi/agno
```

### 2. Explore examples
```bash
python github_integration_examples.py
```

### 3. Read full guide
Open `GITHUB_INTEGRATION_GUIDE.md` for detailed documentation.

### 4. Customize for your needs
Edit the workflow to match your documentation style.

---

## ✅ Summary

**What you have:**
- ✅ Complete GitHub integration workflow
- ✅ LLM-powered documentation search
- ✅ Vector database with semantic search
- ✅ 10 ready-to-use examples
- ✅ Batch processing support
- ✅ Interactive search interface
- ✅ Professional markdown output
- ✅ GitHub token already configured

**Ready to use in 30 seconds:**
```bash
pip install -r requirements_github.txt
python github_documentation_workflow.py agno-agi/agno
```

**Start exploring!** 🚀

---

**Need help?** See `GITHUB_INTEGRATION_GUIDE.md` for detailed documentation.

**Version**: 1.0  
**Last Updated**: November 5, 2025
