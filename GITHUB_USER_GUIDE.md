# 🚀 GitHub Integration - User Guide

**AI-Powered Repository Analysis with Custom Repository Selection**

---

## ✨ New Feature: Interactive Repository Selection

The workflow now **always asks you** which repository you want to analyze!

---

## 🎯 How to Use

### Method 1: Run Without Arguments (Recommended)

```bash
python github_simple_workflow.py
```

**You'll see:**
```
🚀 GitHub Integration - AI-Powered Repository Analysis

📦 Which repository would you like to analyze?

Examples:
  • agno-agi/agno
  • GI-Creations/Linker-2
  • openai/openai-python
  • microsoft/vscode
  • tensorflow/tensorflow

Enter repository name (format: owner/repo):

Repository: _
```

**Type any repository you want:**
```
Repository: your-org/your-repo
```

---

### Method 2: Run With Command Line Argument

```bash
python github_simple_workflow.py GI-Creations/Linker-2
```

**You'll see:**
```
🚀 GitHub Integration - AI-Powered Repository Analysis

📦 Which repository would you like to analyze?

Examples:
  • agno-agi/agno
  • GI-Creations/Linker-2
  • openai/openai-python
  • microsoft/vscode
  • tensorflow/tensorflow

Command line argument detected: GI-Creations/Linker-2
Press Enter to use it, or type a different repo:

Repository [GI-Creations/Linker-2]: _
```

**Options:**
- Press **Enter** to use the suggested repo
- Type a **different repo** to override

---

## 📋 Repository Examples

### Your Repositories
```
GI-Creations/Linker-2
your-username/your-project
your-org/backend
your-org/frontend
```

### Popular Open Source
```
agno-agi/agno
openai/openai-python
anthropic/anthropic-sdk-python
microsoft/vscode
tensorflow/tensorflow
pytorch/pytorch
facebook/react
vercel/next.js
```

### Competitor Analysis
```
competitor/product
competitor/backend
competitor/mobile-app
```

### Learning & Research
```
django/django
rails/rails
golang/go
rust-lang/rust
```

---

## 🎨 Example Sessions

### Session 1: Analyze Your Repository
```bash
$ python github_simple_workflow.py

🚀 GitHub Integration - AI-Powered Repository Analysis

📦 Which repository would you like to analyze?

Repository: GI-Creations/Linker-2

✅ Selected repository: GI-Creations/Linker-2

╭───────── GitHub Workflow ─────────╮
│ 🚀 GitHub Integration Workflow    │
│                                   │
│ Repository: GI-Creations/Linker-2 │
│ GitHub Token: ✅ Loaded from .env │
╰───────────────────────────────────╯

Creating GitHub Agent...
✅ Agent created successfully!

📊 Running Example Queries...

1. Repository Overview
[AI analyzes your repository...]

2. Recent Pull Requests
[AI lists your PRs...]

3. Open Issues Summary
[AI summarizes your issues...]

💬 Interactive Mode
Ask questions about the repository (type 'exit' to quit)

❓ Your question: What features are implemented?
[AI answers based on your repo...]

❓ Your question: Show me recent commits
[AI shows commit history...]

❓ Your question: exit
👋 Exiting...
```

---

### Session 2: Compare Multiple Repositories
```bash
# First run
$ python github_simple_workflow.py

Repository: your-org/backend
[Analyze backend...]

# Second run
$ python github_simple_workflow.py

Repository: competitor/backend
[Analyze competitor...]

# Compare the results!
```

---

### Session 3: Research Open Source Project
```bash
$ python github_simple_workflow.py

Repository: tensorflow/tensorflow

[AI analyzes TensorFlow...]

❓ Your question: How do I contribute?
❓ Your question: What's the architecture?
❓ Your question: Show me recent PRs
```

---

## ✅ Input Validation

The workflow validates your input:

### Valid Format ✅
```
owner/repo
GI-Creations/Linker-2
microsoft/vscode
```

### Invalid Format ❌
```
just-repo-name          ❌ Missing owner
owner-repo              ❌ Missing slash
owner/repo/extra        ❌ Too many parts
```

**If invalid, you'll see:**
```
❌ Invalid format! Please use: owner/repo

Repository: _
```

---

## 💬 Questions You Can Ask

Once in interactive mode, ask anything about the repository:

### General Information
```
❓ What is this repository about?
❓ What's the main purpose?
❓ Who maintains this project?
❓ What's the license?
```

### Technical Details
```
❓ What programming languages are used?
❓ What's the tech stack?
❓ Show me the architecture
❓ What frameworks are used?
```

### Activity & Stats
```
❓ How many stars does it have?
❓ How many contributors?
❓ Show me recent commits
❓ What's the recent activity?
```

### Issues & PRs
```
❓ List all open issues
❓ Show me issues with label "bug"
❓ What PRs are open?
❓ What was merged recently?
```

### Getting Started
```
❓ How do I get started?
❓ Show me the README
❓ What are the installation steps?
❓ How do I contribute?
```

### Code & Features
```
❓ What features are implemented?
❓ Where is feature X located?
❓ Show me the main components
❓ What's in the codebase?
```

---

## 🎯 Use Cases

### 1. Daily Repository Analysis
```bash
# Analyze your work repo every morning
python github_simple_workflow.py

Repository: your-org/project

❓ What issues were opened yesterday?
❓ What PRs need review?
❓ Show me recent activity
```

### 2. Competitive Research
```bash
# Analyze competitor products
python github_simple_workflow.py

Repository: competitor/product

❓ What features do they have?
❓ What's their tech stack?
❓ How active is development?
```

### 3. Open Source Contribution
```bash
# Research before contributing
python github_simple_workflow.py

Repository: awesome-project/repo

❓ How do I contribute?
❓ What issues are good for beginners?
❓ What's the coding style?
```

### 4. Team Onboarding
```bash
# Help new developers understand the codebase
python github_simple_workflow.py

Repository: your-org/backend

❓ What's the architecture?
❓ Where is the authentication code?
❓ How does the API work?
```

### 5. Technology Research
```bash
# Learn about new frameworks
python github_simple_workflow.py

Repository: framework/repo

❓ What are the main features?
❓ Show me code examples
❓ What's the learning curve?
```

---

## 🚀 Quick Start

### Step 1: Run the Script
```bash
python github_simple_workflow.py
```

### Step 2: Enter Repository
```
Repository: owner/repo
```

### Step 3: Wait for Analysis
```
✅ Agent created successfully!
📊 Running Example Queries...
```

### Step 4: Ask Questions
```
❓ Your question: [type your question]
```

### Step 5: Exit When Done
```
❓ Your question: exit
```

---

## 💡 Pro Tips

### Tip 1: Prepare Questions
Before running, prepare a list of questions you want to ask.

### Tip 2: Use Command Line for Speed
```bash
# Quick access to your main repo
python github_simple_workflow.py GI-Creations/Linker-2
# Just press Enter to confirm
```

### Tip 3: Save Output
```bash
python github_simple_workflow.py > analysis.txt
```

### Tip 4: Analyze Multiple Repos
Run the script multiple times with different repos to compare.

### Tip 5: Specific Queries
Be specific in your questions for better answers:
- ❌ "Tell me about issues"
- ✅ "Show me open issues with label 'bug' from last week"

---

## 🔧 Configuration

### Your GitHub Token
Already configured in `.env`:
```bash
GITHUB_TOKEN=github_pat_11BE4A6LA...
```

### Model Settings
Using GPT-3.5-turbo for:
- ✅ Better rate limits
- ✅ Faster responses
- ✅ Cost efficiency

### Rate Limiting
- 2-second delay between queries
- Error handling for rate limits
- Automatic retry logic

---

## 📊 What You Get

### 1. Repository Overview
- Description and purpose
- Programming languages
- Stars, forks, watchers
- Recent activity summary

### 2. Recent Pull Requests
- Last 5 PRs
- Status (open/closed/merged)
- Authors and dates
- PR titles and numbers

### 3. Open Issues Summary
- Total open issues
- Recent issues
- Common labels
- Issue themes

### 4. Interactive Q&A
- Unlimited questions
- AI-powered answers
- Code examples
- Source citations

---

## ✅ Summary

**New Interactive Features:**
- ✅ Always asks for repository name
- ✅ Shows helpful examples
- ✅ Validates input format
- ✅ Supports command line arguments
- ✅ Allows custom repositories
- ✅ Works with any public repo

**Ready to use:**
```bash
python github_simple_workflow.py
```

**Enter any repository you want to analyze!** 🚀

---

**Version**: 2.0 (Interactive)  
**Status**: ✅ PRODUCTION READY  
**Last Updated**: November 5, 2025
