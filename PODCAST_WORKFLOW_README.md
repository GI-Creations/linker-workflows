# Financial Podcast Creation Workflow

Complete end-to-end system for creating investment research podcasts from quarterly earnings and brokerage reports.

## 🎯 Features

### **Dual Knowledge Base Architecture**
- **Investor Presentations KB**: Stores quarterly earnings, investor presentations
- **Brokerage Reports KB**: Stores analyst reports, research notes
- Both use hybrid search (semantic + keyword) for optimal retrieval

### **Specialized Agent Team**
1. **Equity Analyst**: Analyzes company-reported data
2. **Brokerage Analyst**: Analyzes third-party research
3. **Research Synthesizer**: Combines insights
4. **Notion Creator**: Structures content for documentation
5. **Podcast Writer**: Creates engaging scripts
6. **Audio Producer**: Generates high-quality audio

### **Workflow Orchestration**
- Sequential execution with deterministic data flow
- Each step builds on the previous one
- Clear separation of concerns
- Easy to debug and monitor

## 📋 Prerequisites

### Required
- Python 3.11+
- OpenAI API Key (for embeddings and optionally GPT-4)
- Anthropic API Key (for Claude - primary model)

### Optional
- Eleven Labs API Key (for audio generation)
- Notion API Key + Database ID (for document creation)

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install agno sqlalchemy openai anthropic notion-client
```

### 2. Set Up Environment Variables

Create a `.env` file:

```bash
# Required
OPENAI_API_KEY=sk-your-openai-key
ANTHROPIC_API_KEY=sk-ant-your-anthropic-key

# Optional - for audio generation
ELEVEN_LABS_API_KEY=your-elevenlabs-key
ELEVEN_LABS_VOICE_ID=JBFqnCBsd6RMkjVDRZzb

# Optional - for Notion integration
NOTION_API_KEY=secret_your-notion-integration-token
NOTION_DATABASE_ID=your-notion-database-id
```

### 3. Create Folder Structure

```bash
mkdir -p reports/investor_presentations
mkdir -p reports/brokerage_reports
mkdir -p podcast_audio
```

### 4. Add Your Documents

Place PDF files in the appropriate folders:
- Quarterly earnings reports → `reports/investor_presentations/`
- Analyst reports → `reports/brokerage_reports/`

### 5. Run the Workflow

```bash
python podcast_creation_workflow.py
```

## 📖 Usage Examples

### Example 1: Basic Usage

```python
import asyncio
from podcast_creation_workflow import add_investor_presentation, add_brokerage_report, create_podcast

async def main():
    # Add documents
    await add_investor_presentation(
        file_path="reports/investor_presentations/Apple_Q4_2024.pdf",
        name="Apple Q4 2024 Earnings"
    )
    
    await add_brokerage_report(
        file_path="reports/brokerage_reports/Goldman_Sachs_Apple.pdf",
        name="Goldman Sachs Apple Analysis"
    )
    
    # Create podcast
    await create_podcast("Apple Inc Q4 2024 Analysis")

asyncio.run(main())
```

### Example 2: Batch Processing

```python
async def batch_process():
    companies = [
        "Apple Inc Q4 2024",
        "Microsoft Q4 2024",
        "Tesla Q4 2024",
    ]
    
    for company in companies:
        await create_podcast(company)
        print(f"✅ Completed: {company}\n")

asyncio.run(batch_process())
```

### Example 3: Add from URLs

```python
await add_investor_presentation(
    url="https://example.com/earnings/q4-2024.pdf",
    name="Q4 2024 Earnings Report"
)

await add_brokerage_report(
    url="https://example.com/research/analysis.pdf",
    name="Investment Analysis Report"
)
```

## 🔧 Configuration

### Eleven Labs Voice Settings

To customize the voice, set these environment variables:

```bash
# Available voices: https://api.elevenlabs.io/v1/voices
ELEVEN_LABS_VOICE_ID=your_preferred_voice_id
```

Popular voices:
- `JBFqnCBsd6RMkjVDRZzb` - Professional male (default)
- `21m00Tcm4TlvDq8ikWAM` - Professional female
- `AZnzlk1XvdvUeBnXmlld` - Narrative male

### Notion Integration Setup

1. Go to https://www.notion.so/my-integrations
2. Create new integration and copy the API key
3. Create a database in Notion for your reports
4. Share the database with your integration
5. Copy the database ID from the URL
6. Add to `.env`:
   ```bash
   NOTION_API_KEY=secret_your-token
   NOTION_DATABASE_ID=your-database-id
   ```

## 📊 Workflow Steps

The workflow executes these steps sequentially:

### Step 1: Research Analysis
- **Equity Analyst** searches investor presentations KB
- **Brokerage Analyst** searches brokerage reports KB
- Both provide detailed analysis of findings

### Step 2: Research Synthesis
- **Research Synthesizer** combines both analyses
- Creates cohesive investment narrative
- Identifies agreements/disagreements
- Highlights opportunities and risks

### Step 3: Notion Document Creation
- **Notion Creator** formats the synthesis
- Creates structured document with sections:
  - Executive Summary
  - Financial Highlights
  - Analyst Views
  - Investment Thesis
  - Risks
  - Outlook

### Step 4: Podcast Script Creation
- **Podcast Writer** transforms research into engaging script
- Conversational tone, professional content
- Hooks listeners early
- Clear takeaways at end
- Limited to 2000 characters for optimal audio

### Step 5: Audio Generation
- **Audio Producer** uses Eleven Labs
- Generates high-quality MP3
- Saves to `podcast_audio/` folder
- Returns file path and confirmation

## 📁 Directory Structure

```
Linker0511/
├── podcast_creation_workflow.py    # Main workflow file
├── PODCAST_WORKFLOW_README.md      # This file
├── .env                             # Environment variables
├── reports/
│   ├── investor_presentations/     # Earnings reports
│   │   ├── Apple_Q4_2024.pdf
│   │   └── Microsoft_Q4_2024.pdf
│   └── brokerage_reports/          # Analyst reports
│       ├── Goldman_Sachs_Apple.pdf
│       └── Morgan_Stanley_MSFT.pdf
├── podcast_audio/                   # Generated audio files
│   └── Apple_Inc_Q4_2024_20241106_123456.mp3
└── tmp/
    ├── lancedb/                     # Vector databases
    │   ├── investor_presentations/
    │   └── brokerage_reports/
    └── podcast_workflow.db          # SQLite session storage
```

## 🎙️ Output Files

Each workflow run generates:

1. **Notion Document** (if configured)
   - Structured investment research report
   - Professional formatting
   - Shareable with team

2. **Podcast Script**
   - Engaging, conversational format
   - ~2000 characters
   - Ready for audio generation

3. **Audio File** (if Eleven Labs configured)
   - Format: MP3
   - Location: `podcast_audio/`
   - Naming: `{CompanyName}_{Timestamp}.mp3`

## 🔍 Troubleshooting

### Issue: No documents found in knowledge base

**Solution**: Ensure PDFs are properly added:
```python
await add_investor_presentation(file_path="path/to/file.pdf")
```

### Issue: Notion document creation fails

**Check**:
- `NOTION_API_KEY` is set
- `NOTION_DATABASE_ID` is correct
- Integration has access to the database

### Issue: Audio generation fails

**Check**:
- `ELEVEN_LABS_API_KEY` is valid
- You have sufficient credits
- Script is under 2000 characters

### Issue: Knowledge base search returns no results

**Solution**: Add more documents or use more specific queries

## 🎯 Best Practices

### Document Management
- Name files consistently: `{Company}_{Period}_{Source}.pdf`
- Organize by quarters/years
- Keep investor presentations and brokerage reports separate

### Workflow Optimization
- Add multiple reports for comprehensive analysis
- Use specific company names in queries
- Review generated scripts before audio generation

### Quality Control
- Verify document uploads complete successfully
- Check synthesized research for accuracy
- Review podcast scripts for clarity

## 🔐 Security

- Never commit `.env` file to version control
- Rotate API keys regularly
- Use environment-specific credentials
- Limit database access permissions

## 📈 Advanced Features

### Custom Analysis Prompts

Modify agent instructions in `podcast_creation_workflow.py`:

```python
equity_analyst = Agent(
    instructions=[
        "Your custom instruction here",
        "Focus on specific metrics",
        # ... more instructions
    ],
)
```

### Multi-Session Management

```python
# Track different companies separately
await create_podcast(
    company_name="Apple Inc Q4 2024",
    session_id="apple_q4_2024"
)

await create_podcast(
    company_name="Microsoft Q4 2024",
    session_id="msft_q4_2024"
)
```

### Workflow Monitoring

Check workflow execution in SQLite database:

```bash
sqlite3 tmp/podcast_workflow.db
SELECT * FROM podcast_workflow_session;
```

## 🤝 Support

For issues or questions:
1. Check the troubleshooting section
2. Review agent logs in console output
3. Verify all API keys are valid
4. Ensure documents are properly formatted PDFs

## 📝 License

This workflow is provided as-is for internal use.

---

**Created with**: Agno Framework  
**Last Updated**: November 6, 2025
