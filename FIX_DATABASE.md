# 🔧 Fix RL Database - Data Not Retrieving

## ❌ **Problem**
Data is not being retrieved from the RL database.

## 🔍 **Diagnose the Issue**

Run this to check what's wrong:
```bash
python check_databases.py
```

This will show you:
- ✅ Which databases have data
- ❌ Which databases are empty
- 📁 What papers are in your folders

---

## ✅ **Fix the Issue**

### **Solution 1: Fix RL Database (Recommended)**

Run this script to properly load your RL papers:
```bash
python fix_rl_database.py
```

**What it does:**
1. Finds your 2 RL papers in `papers/RL/`
2. Loads them into the `rl_papers` database
3. Verifies data is retrievable
4. Creates a working agent
5. Tests with a query

**Time**: 2-3 minutes

---

### **Solution 2: Complete System Reset**

If the above doesn't work, reset everything:

```bash
# 1. Clear all databases
rmdir /s /q tmp\lancedb

# 2. Run unified setup
python unified_query_system.py
# Choose option 1
```

---

## 🧪 **Verify It's Fixed**

After running the fix, test it:

```bash
# Test 1: Check databases
python check_databases.py

# Test 2: Query your papers
python query.py "What papers do I have?" --kb rl

# Test 3: Direct query
python -c "import asyncio; from fix_rl_database import agent; asyncio.run(agent.arun('What papers do I have?'))"
```

---

## 🔍 **Common Issues and Solutions**

### **Issue 1: "No PDF files found"**
**Problem**: Papers directory is empty

**Solution**:
```bash
# Check if papers exist
dir papers\*.pdf /s

# If no papers, add them
copy "C:\path\to\your\papers\*.pdf" papers\RL\
```

---

### **Issue 2: "Database is empty"**
**Problem**: Papers exist but not loaded into database

**Solution**:
```bash
python fix_rl_database.py
```

---

### **Issue 3: "Error during verification"**
**Problem**: Database exists but search fails

**Solution**:
```bash
# Clear and rebuild
rmdir /s /q tmp\lancedb\rl_papers
python fix_rl_database.py
```

---

### **Issue 4: "OpenAI API error"**
**Problem**: API key issue

**Solution**:
```bash
# Check API key
type .env | findstr OPENAI_API_KEY

# If not set, add it to .env file
echo OPENAI_API_KEY=your-key-here >> .env
```

---

## 📊 **Expected Output (When Fixed)**

When you run `python fix_rl_database.py`, you should see:

```
🔧 Fixing RL Database
============================================================

📁 Step 1: Finding RL Papers...
✅ Found 2 papers:
   1. A Survey of Reinforcement Learning for Large Reasoning Models.pdf
   2. The Era of Experience Paper.pdf

📚 Step 2: Creating RL Papers Knowledge Base...
✅ Knowledge base created

📄 Step 3: Loading Papers into Database...
   Processing: A Survey of Reinforcement Learning for Large Reasoning Models.pdf
   Processing: The Era of Experience Paper.pdf
   Adding 2 papers to database...
✅ Successfully added 2 papers!

🔍 Step 4: Verifying Data Retrieval...
✅ Successfully retrieved 3 results!

📄 Sample results:
1. Content preview:
   Reinforcement learning techniques for large language models...

🤖 Step 5: Creating RL Papers Agent...
✅ Agent created: RL Papers Analyst

🧪 Step 6: Testing Agent with Query...
📝 Test Query 1: What papers do I have in my RL database?
------------------------------------------------------------
✅ Response received:
You have 2 papers in your RL database:
1. A Survey of Reinforcement Learning for Large Reasoning Models
2. The Era of Experience Paper
...

============================================================
✅ RL Database Fixed and Verified!
============================================================
```

---

## 🚀 **Quick Fix Commands**

```bash
# Diagnose
python check_databases.py

# Fix
python fix_rl_database.py

# Test
python query.py "What papers do I have?" --kb rl
```

---

## ✅ **After Fix - How to Query**

Once fixed, you can query in multiple ways:

### **Method 1: Command Line**
```bash
python query.py "What RL techniques are discussed?" --kb rl
```

### **Method 2: Interactive**
```bash
python unified_query_system.py
# Choose option 2
# Select option 1 (Query RL Papers)
```

### **Method 3: Python**
```python
import asyncio
from fix_rl_database import agent

async def query():
    response = await agent.arun("What papers do I have?")
    print(response.content)

asyncio.run(query())
```

---

## 📞 **Still Not Working?**

If the issue persists:

1. **Check papers exist**:
   ```bash
   dir papers\RL\*.pdf
   ```

2. **Check API key**:
   ```bash
   python -c "from dotenv import load_dotenv; import os; load_dotenv(); print('API Key:', 'SET' if os.getenv('OPENAI_API_KEY') else 'NOT SET')"
   ```

3. **Check Python packages**:
   ```bash
   pip list | findstr agno
   pip list | findstr lancedb
   ```

4. **Full reset**:
   ```bash
   rmdir /s /q tmp
   python fix_rl_database.py
   ```

---

## 🎯 **Summary**

**Problem**: RL database not retrieving data

**Solution**: 
```bash
python fix_rl_database.py
```

**Verify**:
```bash
python query.py "What papers do I have?" --kb rl
```

**That's it!** 🎉
