# 🎯 Quick Command Reference

## 📥 Upload Papers

### Check current papers
```bash
dir papers\*.pdf
```

### Copy papers from Downloads
```bash
copy "%USERPROFILE%\Downloads\*.pdf" papers\
```

### Copy papers from specific folder
```bash
copy "C:\path\to\your\papers\*.pdf" papers\
```

---

## 🚀 Setup and Test

### Create knowledge base
```bash
python quick_add_papers.py
```

### Test the system
```bash
python test_with_papers.py
```

### Quick test with ArXiv
```bash
python test_research_quick.py
```

### Verify system
```bash
python test_research_system.py
```

---

## 🔍 Query Your Papers

### Python one-liner
```bash
python -c "import asyncio; from academic_research_assistant import private_papers_analyst; asyncio.run(private_papers_analyst.arun('What papers do I have?').then(lambda r: print(r.content)))"
```

### Interactive Python
```bash
python
```
```python
import asyncio
from academic_research_assistant import private_papers_analyst

async def query(question):
    response = await private_papers_analyst.arun(question)
    print(response.content)

# Ask questions
asyncio.run(query("What papers do I have?"))
asyncio.run(query("Summarize the main topics"))
asyncio.run(query("What methodologies are used?"))
```

---

## 🌐 Web Interface

### Start web server
```bash
python academic_research_assistant.py
```

Then open: http://localhost:8000

---

## 📚 Sample Papers to Download

### Download with PowerShell
```powershell
# Attention is All You Need
Invoke-WebRequest -Uri "https://arxiv.org/pdf/1706.03762.pdf" -OutFile "papers\attention.pdf"

# GPT-3
Invoke-WebRequest -Uri "https://arxiv.org/pdf/2005.14165.pdf" -OutFile "papers\gpt3.pdf"

# BERT
Invoke-WebRequest -Uri "https://arxiv.org/pdf/1810.04805.pdf" -OutFile "papers\bert.pdf"
```

### Or download manually
1. https://arxiv.org/pdf/1706.03762.pdf → Save to papers\
2. https://arxiv.org/pdf/2005.14165.pdf → Save to papers\
3. https://arxiv.org/pdf/1810.04805.pdf → Save to papers\

---

## 🔧 Troubleshooting

### Check API key
```bash
python -c "from dotenv import load_dotenv; import os; load_dotenv(); print('API Key:', 'SET' if os.getenv('OPENAI_API_KEY') else 'NOT SET')"
```

### Clear database and restart
```bash
rmdir /s /q tmp\lancedb
python quick_setup.py
```

### Reinstall packages
```bash
pip install -r requirements_research.txt
```

---

## ⚡ Complete Workflow

```bash
# 1. Add papers
copy "C:\your\papers\*.pdf" papers\

# 2. Verify
dir papers\*.pdf

# 3. Create knowledge base
python quick_add_papers.py

# 4. Test
python test_with_papers.py

# 5. Query
python
>>> import asyncio
>>> from academic_research_assistant import private_papers_analyst
>>> asyncio.run(private_papers_analyst.arun("Summarize my papers"))
```

---

## 📖 Documentation Files

- **START_HERE.md** - Quick start guide
- **UPLOAD_AND_TEST.md** - Detailed upload instructions
- **ADD_PAPERS_GUIDE.md** - Complete paper management guide
- **KNOWLEDGE_BASE_SUMMARY.md** - Knowledge base overview
- **README_RESEARCH_ASSISTANT.md** - Full system documentation

---

**Need help? Check START_HERE.md or UPLOAD_AND_TEST.md**
