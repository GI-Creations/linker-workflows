# 🚀 Quick Start: Upload Papers and Test

## Step 1: Upload Your PDF Papers (Choose ONE method)

### **Method A: Windows File Explorer (Easiest)**
1. Open File Explorer
2. Navigate to: `C:\Users\omkar\Downloads\Linker0511\papers\`
3. Copy/paste or drag your PDF files into this folder

### **Method B: Command Line**
```bash
# Copy one paper
copy "C:\path\to\your\paper.pdf" "C:\Users\omkar\Downloads\Linker0511\papers\"

# Copy all papers from a folder
copy "C:\path\to\your\papers\*.pdf" "C:\Users\omkar\Downloads\Linker0511\papers\"
```

### **Method C: Download Sample Papers (For Testing)**
If you don't have papers yet, download some from ArXiv:
1. Go to https://arxiv.org/
2. Search for papers in your field
3. Download PDFs
4. Save them to `C:\Users\omkar\Downloads\Linker0511\papers\`

---

## Step 2: Verify Papers Are Uploaded

Run this command to check:
```bash
python -c "from pathlib import Path; papers = list(Path('papers').glob('*.pdf')); print(f'Found {len(papers)} papers:'); [print(f'  - {p.name}') for p in papers]"
```

---

## Step 3: Create Your Knowledge Base

Run the quick add script:
```bash
python quick_add_papers.py
```

When prompted, enter:
- **Knowledge Base Name**: `My Research Papers` (or your choice)
- **Description**: `My collection of research papers` (or your choice)
- **Research Area**: `machine_learning` (or your field)

The script will:
- ✅ Find your PDF files
- ✅ Create a knowledge base
- ✅ Add all papers to the database
- ✅ Create a specialized agent
- ✅ Run a test query

---

## Step 4: Test Your Knowledge Base

After setup, test with these queries:
```bash
python test_with_papers.py
```

Or manually test:
```python
python
>>> import asyncio
>>> from academic_research_assistant import private_papers_analyst
>>> 
>>> async def test():
...     response = await private_papers_analyst.arun("What papers do I have?")
...     print(response.content)
>>> 
>>> asyncio.run(test())
```

---

## 🎯 Complete Example Workflow

```bash
# 1. Check if you have papers
dir papers\*.pdf

# 2. If no papers, add some (copy your PDFs to papers\ folder)

# 3. Run quick setup
python quick_add_papers.py

# 4. Test the system
python test_research_quick.py
```

---

## 📁 Directory Structure

```
C:\Users\omkar\Downloads\Linker0511\
├── papers\                    ← PUT YOUR PDF FILES HERE
│   ├── paper1.pdf
│   ├── paper2.pdf
│   └── paper3.pdf
├── my_research\               ← OR HERE FOR PERSONAL PAPERS
│   └── my_paper.pdf
└── tmp\lancedb\               ← Database (auto-created)
```

---

## 🔧 Troubleshooting

### No PDF files found?
```bash
# Check papers directory
dir papers

# Add papers manually
copy "C:\Downloads\*.pdf" papers\
```

### Script errors?
```bash
# Verify environment
python test_research_system.py

# Check API key
python -c "from dotenv import load_dotenv; import os; load_dotenv(); print('API Key:', 'SET' if os.getenv('OPENAI_API_KEY') else 'NOT SET')"
```

### Need sample papers?
Download from ArXiv:
- https://arxiv.org/abs/1706.03762 (Attention is All You Need)
- https://arxiv.org/abs/2005.14165 (GPT-3)
- https://arxiv.org/abs/1810.04805 (BERT)

---

## ✅ Success Checklist

- [ ] PDF papers in `papers/` folder
- [ ] Ran `python quick_add_papers.py`
- [ ] Knowledge base created successfully
- [ ] Test query returned results
- [ ] Ready to query your papers!

---

## 🎓 Next Steps

Once working:
1. Add more papers to `papers/` folder
2. Run `quick_add_papers.py` again to add them
3. Query your papers with natural language
4. Generate literature reviews
5. Identify research gaps

**You're ready to go! 🚀**
