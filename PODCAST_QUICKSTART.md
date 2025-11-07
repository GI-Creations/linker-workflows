# 🎙️ Podcast Creation Workflow - Quick Start Guide

Get up and running with the Financial Podcast Creation System in 5 minutes!

## ✅ Step 1: Check Your Environment

Your `.env` file should already have these keys configured:
```bash
OPENAI_API_KEY=sk-proj-...  ✅ (Already configured)
ANTHROPIC_API_KEY=sk-ant-...  ✅ (Already configured)
```

**Optional** (for full features):
```bash
ELEVEN_LABS_API_KEY=your_key_here  # For audio generation
ELEVEN_LABS_VOICE_ID=JBFqnCBsd6RMkjVDRZzb  # Voice selection
NOTION_API_KEY=secret_...  # For Notion documents
NOTION_DATABASE_ID=your_db_id  # Notion database
```

## ✅ Step 2: Add Your Documents

### Option A: Use Existing Folders (Recommended)
```bash
# Copy your PDFs to these folders:
reports/investor_presentations/  # ← Quarterly earnings, investor decks
reports/brokerage_reports/       # ← Analyst reports, research notes
```

### Option B: Use the Batch Runner
```bash
python run_podcast_batch.py
# Select option 3 (Interactive mode)
# Follow prompts to add documents
```

## ✅ Step 3: Create Your First Podcast

### Quick Demo (Auto-scan):
```bash
python run_podcast_batch.py
# Select option 2 (Auto-scan and process all documents)
# Enter a company/topic name when prompted
```

### Full Workflow:
```bash
python podcast_creation_workflow.py
# Follow the prompts
```

### Programmatic Usage:
```python
import asyncio
from podcast_creation_workflow import add_investor_presentation, add_brokerage_report, create_podcast

async def main():
    # Add documents
    await add_investor_presentation(
        file_path="reports/investor_presentations/Apple_Q4_2024.pdf"
    )
    
    await add_brokerage_report(
        file_path="reports/brokerage_reports/Goldman_Sachs_Apple.pdf"
    )
    
    # Create podcast
    await create_podcast("Apple Inc Q4 2024 Analysis")

asyncio.run(main())
```

## 📊 What You'll Get

After running the workflow, you'll receive:

1. **✅ Research Analysis**
   - Equity analyst findings
   - Brokerage analyst insights
   - Combined synthesis

2. **✅ Notion Document** (if configured)
   - Executive summary
   - Financial highlights
   - Analyst views
   - Investment thesis
   - Risk factors

3. **✅ Podcast Script**
   - Engaging, conversational format
   - Professional but accessible
   - ~2000 characters

4. **✅ Audio File** (if Eleven Labs configured)
   - Location: `podcast_audio/`
   - Format: MP3
   - Professional voice quality

## 🎯 Example Workflows

### Scenario 1: Quick Analysis
```bash
# 1. Add one investor presentation
cp ~/Downloads/Apple_Earnings.pdf reports/investor_presentations/

# 2. Run auto-scan
python run_podcast_batch.py
# Choose option 2
# Enter "Apple Q4 2024" as topic
```

### Scenario 2: Comprehensive Research
```bash
# 1. Add multiple documents
cp ~/Downloads/Apple_Q4_Earnings.pdf reports/investor_presentations/
cp ~/Downloads/Goldman_Sachs_Apple.pdf reports/brokerage_reports/
cp ~/Downloads/Morgan_Stanley_Apple.pdf reports/brokerage_reports/
cp ~/Downloads/JPMorgan_Apple.pdf reports/brokerage_reports/

# 2. Create detailed podcast
python podcast_creation_workflow.py
# Enter "Apple Inc Q4 2024 - Comprehensive Analysis"
```

### Scenario 3: Batch Multiple Companies
```bash
# 1. Organize by company
reports/investor_presentations/
  ├── Apple_Q4_2024.pdf
  ├── Microsoft_Q4_2024.pdf
  └── Tesla_Q4_2024.pdf

reports/brokerage_reports/
  ├── Apple_Goldman_Sachs.pdf
  ├── Microsoft_Morgan_Stanley.pdf
  └── Tesla_JPMorgan.pdf

# 2. Edit run_podcast_batch.py to add your companies
# 3. Run batch processor
python run_podcast_batch.py
# Choose option 1 (Batch process)
```

## 🔍 Verify It's Working

### Check 1: Documents Added
```python
# Run this in Python
from podcast_creation_workflow import investor_presentations_kb, brokerage_reports_kb

# Should show your documents
print("Investor presentations loaded")
print("Brokerage reports loaded")
```

### Check 2: Output Files
```bash
# After running workflow, check:
ls podcast_audio/  # Should contain MP3 files
ls tmp/lancedb/    # Should contain vector databases
ls tmp/            # Should contain podcast_workflow.db
```

## 🛠️ Troubleshooting

### Issue: No output generated
**Fix**: Check that you've added documents to the knowledge bases

### Issue: Audio generation fails
**Fix**: 
1. Verify `ELEVEN_LABS_API_KEY` is set
2. Check you have credits at https://elevenlabs.io
3. Ensure script is under 2000 characters

### Issue: Notion creation fails
**Fix**:
1. Verify `NOTION_API_KEY` is set
2. Check `NOTION_DATABASE_ID` is correct
3. Ensure integration has access to the database

### Issue: "No documents found"
**Fix**: Add PDFs to the correct folders:
```bash
# Check these folders exist and contain PDFs:
ls reports/investor_presentations/
ls reports/brokerage_reports/
```

## 📚 Next Steps

1. ✅ **Read Full Documentation**: `PODCAST_WORKFLOW_README.md`
2. ✅ **Customize Agents**: Edit agent instructions in `podcast_creation_workflow.py`
3. ✅ **Set Up Notion**: Configure Notion integration for document storage
4. ✅ **Get Eleven Labs**: Sign up for audio generation capabilities
5. ✅ **Batch Process**: Use `run_podcast_batch.py` for multiple companies

## 💡 Pro Tips

1. **Name your files clearly**: `{Company}_{Period}_{Source}.pdf`
   - Example: `Apple_Q4_2024_Earnings.pdf`
   - Example: `Apple_2024_Goldman_Sachs.pdf`

2. **Organize by period**: Create subfolders
   ```
   reports/investor_presentations/2024/Q4/
   reports/brokerage_reports/2024/Q4/
   ```

3. **Review before audio generation**: Check the podcast script first

4. **Use session IDs**: Track different analyses
   ```python
   await create_podcast(
       company_name="Apple Inc",
       session_id="apple_q4_2024_v1"
   )
   ```

5. **Start small**: Begin with 1-2 documents, then scale up

## 🎉 You're Ready!

Your podcast creation workflow is now set up. Start by:

```bash
# Quick test
python podcast_creation_workflow.py
```

For questions, check:
- Full README: `PODCAST_WORKFLOW_README.md`
- Batch examples: `run_podcast_batch.py`
- Main workflow: `podcast_creation_workflow.py`

---

**Happy Podcasting! 🎙️**
