# 🎯 Query ANY Knowledge Base - Complete Guide

## ✅ **You Can Now Query EVERYTHING!**

I've created a unified system where you can query ANY knowledge base from one place.

---

## 📚 **Available Knowledge Bases**

### **1. RL Papers** (Your Local Papers)
- Your 2 RL papers on LLM reasoning
- Location: `papers/RL/`

### **2. ArXiv Papers** (Recent Preprints)
- Papers downloaded from ArXiv
- Latest research on your topics

### **3. All Papers Combined**
- Both your papers AND ArXiv papers
- Comprehensive search across everything

---

## 🚀 **Setup (Run Once)**

### **Step 1: Setup the Unified System**
```bash
python unified_query_system.py
```

Choose option **1** (Setup system)

This will:
- ✅ Add your 2 RL papers to knowledge base
- ✅ Download recent ArXiv papers on RL for LLMs
- ✅ Create combined knowledge base
- ✅ Set up 5 specialized agents
- ✅ Ready to query everything!

**Takes 3-5 minutes, then you're done!**

---

## 🔍 **How to Query**

### **Method 1: Interactive Interface** (Easiest)

```bash
python unified_query_system.py
```

Choose option **2** (Interactive query)

Then select:
1. Query RL Papers only
2. Query ArXiv Papers only
3. Query All Papers
4. Use Research Team (comprehensive)
5. Comparative Analysis

Enter your question and get instant answers!

---

### **Method 2: Command Line** (Fastest)

```bash
# Query all knowledge bases (default)
python query.py "What RL techniques are used for LLM reasoning?"

# Query specific knowledge base
python query.py "Summarize my RL papers" --kb rl
python query.py "What are recent ArXiv papers?" --kb arxiv
python query.py "Compare all papers" --kb all
python query.py "Comprehensive analysis" --kb team
python query.py "Compare findings" --kb compare
```

---

### **Method 3: Python Script**

```python
import asyncio
from unified_query_system import (
    query_rl_papers,
    query_arxiv_papers,
    query_all_papers,
    query_with_team
)

# Query your RL papers
asyncio.run(query_rl_papers("What are the main RL techniques?"))

# Query ArXiv papers
asyncio.run(query_arxiv_papers("What are recent developments?"))

# Query everything
asyncio.run(query_all_papers("Comprehensive overview"))

# Use research team (best results)
asyncio.run(query_with_team("Compare RL approaches"))
```

---

## 🤖 **Available Agents**

### **1. RL Papers Analyst**
- Analyzes YOUR local RL papers
- Focuses on your specific papers
- **Use for**: Questions about your papers

### **2. ArXiv Papers Researcher**
- Analyzes recent ArXiv papers
- Focuses on latest developments
- **Use for**: Recent trends and innovations

### **3. All Papers Analyst**
- Analyzes ALL papers together
- Comprehensive view
- **Use for**: Broad questions across all sources

### **4. Comparative Analyst**
- Compares findings across sources
- Identifies consensus and conflicts
- **Use for**: Comparing different approaches

### **5. Research Team** (Recommended)
- Uses ALL agents together
- Most comprehensive analysis
- **Use for**: Complex questions needing full context

---

## 💡 **Example Queries**

### **Query Your RL Papers:**
```bash
python query.py "What RL techniques are in my papers?" --kb rl
python query.py "Summarize my RL research" --kb rl
python query.py "What methodologies do I use?" --kb rl
```

### **Query ArXiv Papers:**
```bash
python query.py "What are recent RL developments?" --kb arxiv
python query.py "Latest papers on LLM reasoning" --kb arxiv
python query.py "State-of-the-art RL methods" --kb arxiv
```

### **Query Everything:**
```bash
python query.py "Compare RL techniques across all papers" --kb all
python query.py "What are research gaps?" --kb all
python query.py "Generate literature review" --kb all
```

### **Use Research Team (Best Results):**
```bash
python query.py "Comprehensive analysis of RL for LLMs" --kb team
python query.py "Compare my research with recent work" --kb team
python query.py "What should I research next?" --kb team
```

### **Comparative Analysis:**
```bash
python query.py "Compare methodologies" --kb compare
python query.py "Identify consensus and conflicts" --kb compare
python query.py "What are different approaches?" --kb compare
```

---

## 📊 **Query Targets Explained**

| Target | What It Queries | Best For |
|--------|----------------|----------|
| `rl` | Your local RL papers | Questions about YOUR papers |
| `arxiv` | ArXiv papers only | Recent developments |
| `all` | All papers combined | Broad comprehensive questions |
| `team` | Uses all agents | Complex analysis (RECOMMENDED) |
| `compare` | Comparative analysis | Comparing approaches |

---

## 🎯 **Recommended Workflow**

### **First Time Setup:**
```bash
# 1. Setup the system (run once)
python unified_query_system.py
# Choose option 1

# 2. Test with a query
python query.py "What papers do I have?" --kb team
```

### **Daily Usage:**
```bash
# Quick queries
python query.py "your question" --kb team

# Or interactive mode
python unified_query_system.py
# Choose option 2
```

---

## 🔧 **Advanced Features**

### **Search Specific Knowledge Base:**
```python
from unified_query_system import rl_papers_kb, arxiv_papers_kb

# Search RL papers
results = await rl_papers_kb.asearch(
    query="reinforcement learning techniques",
    max_results=5
)

# Search ArXiv papers
results = await arxiv_papers_kb.asearch(
    query="LLM reasoning",
    max_results=5
)
```

### **Filter by Metadata:**
```python
# Search with filters
results = await rl_papers_kb.asearch(
    query="RL techniques",
    filters={"source": "local_papers"}
)

results = await arxiv_papers_kb.asearch(
    query="LLM reasoning",
    filters={"source": "arxiv"}
)
```

---

## ✅ **Quick Command Reference**

### Setup (Run Once):
```bash
python unified_query_system.py
# Choose option 1
```

### Query Commands:
```bash
# Interactive
python unified_query_system.py
# Choose option 2

# Command line
python query.py "your question"
python query.py "your question" --kb rl
python query.py "your question" --kb arxiv
python query.py "your question" --kb all
python query.py "your question" --kb team
python query.py "your question" --kb compare
```

---

## 🎓 **Example Session**

```bash
# Setup (first time only)
$ python unified_query_system.py
Choose option: 1
✅ Added 2 local papers
✅ Added 6 ArXiv papers
✅ Unified Query System Ready!

# Query your papers
$ python query.py "What RL techniques are in my papers?" --kb rl
📊 Response:
Your papers discuss several RL techniques including:
1. Experience replay for LLMs
2. Reinforcement learning from human feedback (RLHF)
3. Policy gradient methods for reasoning tasks
...

# Query everything
$ python query.py "Compare my research with recent work" --kb team
📊 Team Response:
Comparing your papers with recent ArXiv research:
- Your papers focus on experience replay...
- Recent ArXiv papers emphasize...
- Key differences include...
- Research gaps identified...
```

---

## 🚀 **Start Now!**

### **Step 1: Setup**
```bash
python unified_query_system.py
```
Choose option 1

### **Step 2: Query**
```bash
python query.py "What are the main RL techniques for LLM reasoning?" --kb team
```

**That's it! You can now query ANY knowledge base!** 🎉

---

## 💡 **Tips**

1. **Use `--kb team`** for best results (uses all agents)
2. **Use `--kb rl`** for questions about YOUR papers
3. **Use `--kb arxiv`** for recent developments
4. **Use `--kb compare`** to compare different approaches
5. **Interactive mode** is great for exploring multiple questions

---

## 📞 **Need Help?**

- **Setup issues**: Run `python test_research_system.py`
- **Query errors**: Make sure you ran setup first
- **No results**: Check if papers were added successfully

**You're ready to query everything!** 🎓📚✨
