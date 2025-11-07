# Pitch Deck Analyzer - 5-Minute Quickstart 🚀

Get up and running with pitch deck analysis in 5 minutes!

---

## ⚡ Quick Setup

### **Step 1: Install Dependencies (30 seconds)**

```bash
pip install agno openai anthropic notion-client
```

---

### **Step 2: Configure Environment (1 minute)**

Create `.env` file:

```bash
# Required
OPENAI_API_KEY=sk-proj-your_key_here
OPENROUTER_API_KEY=sk-or-v1-your_key_here
NOTION_API_KEY=ntn_your_key_here

# Optional but recommended
INVESTMENT_THESIS_PAGE_ID=your_page_id
PITCH_RESULTS_PAGE_ID=your_page_id
```

**Get your API keys:**
- OpenAI: https://platform.openai.com/api-keys
- OpenRouter: https://openrouter.ai/keys
- Notion: https://www.notion.so/my-integrations

---

### **Step 3: Create Investment Thesis in Notion (2 minutes)**

1. Create a new Notion page
2. Add your investment criteria:

```markdown
# Investment Thesis

## Focus Areas
- B2B SaaS
- AI/ML Applications
- Fintech

## Stage
- Seed to Series A
- $500K - $5M rounds

## Metrics
- ARR > $100K
- MoM Growth > 10%
- Strong technical team

## Deal Breakers
- Hardware-heavy
- No technical founder
- Unclear revenue model
```

3. Copy the page ID from URL:
   ```
   https://notion.so/Investment-Thesis-[THIS_IS_YOUR_PAGE_ID]
   ```

4. Add to `.env`:
   ```bash
   INVESTMENT_THESIS_PAGE_ID=paste_id_here
   ```

---

### **Step 4: Add Pitch Decks (30 seconds)**

```bash
# Folder is auto-created, just add PDFs
cp ~/Downloads/*.pdf pitch_decks/

# Or manually create folder and add decks
mkdir pitch_decks
cp startup_pitch_deck.pdf pitch_decks/
```

**Tip:** Name files with company names for easy identification:
- ✅ `Acme_AI_Pitch.pdf`
- ✅ `Startup_Name.pdf`
- ❌ `Pitch Deck (1).pdf`

---

### **Step 5: Run Analysis (30 seconds)**

```bash
python pitch_deck_analyzer.py
```

That's it! 🎉

---

## 📊 Example Run

```
🎯 Pitch Deck Analyzer - Investment Thesis Alignment
============================================================

📋 Fetching Investment Thesis from Notion...
✅ Investment thesis loaded (1,234 characters)

📊 Loading 3 pitch decks...
✅ Added pitch deck: Acme_AI
✅ Added pitch deck: DataFlow
✅ Added pitch deck: FinTech_Startup

✅ Loaded 3 pitch decks
   Companies: Acme_AI, DataFlow, FinTech_Startup

------------------------------------------------------------
Analyze 3 pitch decks against thesis? (y/n): y

🚀 Starting Parallel Analysis
============================================================

🔍 Analyzing: Acme_AI
🔍 Analyzing: DataFlow
🔍 Analyzing: FinTech_Startup

✅ All Analyses Complete

📊 Generating Comparative Report...

💾 Saving Results
============================================================
✅ Report saved to: investment_analysis_20251106_140530.md
✅ Report saved to Notion

🎉 Analysis Complete!
============================================================
📊 Analyzed: 3 startups
📄 Report: investment_analysis_20251106_140530.md
📝 Notion: https://notion.so/your_page_id
============================================================
```

---

## 📄 What You Get

### **1. Markdown Report (Local File)**

```markdown
# Investment Analysis Report

## Rankings
1. Acme_AI - 87/100 (Strong Pass)
2. FinTech_Startup - 82/100 (Strong Pass)
3. DataFlow - 65/100 (Pass)

## Top Recommendation: Acme_AI

### Scores
- Strategic Fit: 9/10
- Team Quality: 10/10
- Traction: 8/10
- Total: 87/100

### Key Strengths
- Strong technical team with AI expertise
- $2M ARR, 25% MoM growth
- Clear competitive advantage

### Recommendation
Schedule partner meeting immediately.
```

### **2. Notion Report (Automated Upload)**

Beautifully formatted report in Notion with:
- Executive summary
- Rankings table
- Individual analyses
- Comparative insights
- Next steps

---

## 🎯 Common Use Cases

### **Deal Flow Review**
```bash
# Every Monday
python pitch_deck_analyzer.py
# Review top 3 in partner meeting
```

### **Quick Screening**
```bash
# Single deck evaluation
cp new_deck.pdf pitch_decks/
python pitch_deck_analyzer.py
# Get instant score
```

### **Batch Processing**
```bash
# Analyze 20 decks at once
cp investor_day/*.pdf pitch_decks/
python pitch_deck_analyzer.py
# Parallel processing = fast results
```

---

## 💡 Pro Tips

### **Improve Accuracy**

1. **Clear Thesis**: Be specific about criteria
2. **Complete Decks**: Ensure all key slides present
3. **Consistent Format**: Use standard templates

### **Save Time**

1. **Batch Analysis**: Process multiple decks together
2. **Reuse Thesis**: Update Notion page, no code changes
3. **Automated Reports**: Notion integration = no manual work

### **Better Decisions**

1. **Compare Scores**: See relative rankings
2. **Track Trends**: Save historical reports
3. **Team Alignment**: Share Notion reports

---

## 🆘 Troubleshooting

### **"No pitch decks found"**
```bash
# Check folder exists
ls pitch_decks/

# Add PDFs
cp your_deck.pdf pitch_decks/
```

### **"Error fetching Notion page"**
```bash
# Verify page ID in .env
# Check Notion API key is valid
# Ensure page is shared with integration
```

### **"API rate limit"**
```bash
# Process fewer decks at once
# Wait a few minutes
# Check API key quota
```

---

## 🚀 Next Steps

1. ✅ **Refine Thesis**: Update criteria based on results
2. ✅ **Add More Decks**: Build your pipeline
3. ✅ **Share Reports**: Get team feedback
4. ✅ **Track Winners**: Monitor scoring over time

---

## 📚 Full Documentation

See `PITCH_DECK_ANALYZER_README.md` for:
- Complete feature list
- Advanced configuration
- API reference
- Scoring methodology

---

## 🎉 You're Ready!

Start analyzing pitch decks and find your next unicorn! 🦄

---

**Questions?** Check the full README or reach out to the team.

**Happy Investing! 💰**
