# Pitch Deck Analyzer - Investment Thesis Alignment System

## 🎯 Overview

An AI-powered system that analyzes multiple startup pitch decks **in parallel** against your investment thesis stored in Notion. Perfect for VC firms, angel investors, and investment committees who need to evaluate multiple opportunities efficiently.

---

## ✨ Key Features

### **1. Investment Thesis Integration**
- ✅ Fetches investment criteria from Notion
- ✅ Supports complex multi-dimensional theses
- ✅ Includes focus areas, stage preferences, metrics

### **2. Parallel Analysis**
- ✅ Analyzes multiple pitch decks simultaneously
- ✅ Extracts 8 key dimensions from each deck
- ✅ Fast processing with concurrent evaluation

### **3. Intelligent Scoring**
- ✅ 10-dimension scoring framework (0-10 each)
- ✅ Total score out of 100
- ✅ Clear recommendations (Strong Pass, Pass, Maybe, No)

### **4. Comparative Insights**
- ✅ Ranks all startups by alignment
- ✅ Identifies top investment opportunities
- ✅ Highlights unique differentiators

### **5. Automated Reporting**
- ✅ Generates markdown reports
- ✅ Saves directly to Notion
- ✅ Ready for investment committee review

---

## 📊 System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    INVESTMENT THESIS                         │
│                    (Notion Page)                             │
│                                                              │
│  • Focus Sectors          • Geographic Focus                 │
│  • Stage Preferences      • Key Metrics                      │
│  • Deal Breakers          • Investment Criteria              │
└────────────────────────────┬────────────────────────────────┘
                             ↓
┌─────────────────────────────────────────────────────────────┐
│                    PITCH DECKS FOLDER                         │
│                    (pitch_decks/)                            │
│                                                              │
│  Startup_A.pdf    Startup_B.pdf    Startup_C.pdf            │
│  Startup_D.pdf    Startup_E.pdf    ...                      │
└────────────────────────────┬────────────────────────────────┘
                             ↓
┌─────────────────────────────────────────────────────────────┐
│              PARALLEL ANALYSIS ENGINE                         │
│              (OpenAI GPT-4o)                                 │
│                                                              │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │ Pitch Deck   │  │ Pitch Deck   │  │ Pitch Deck   │      │
│  │ Analyst #1   │  │ Analyst #2   │  │ Analyst #3   │      │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘      │
│         │                 │                 │               │
│         └─────────────────┼─────────────────┘               │
│                           ↓                                 │
│                  ┌─────────────────┐                        │
│                  │ Thesis Matcher  │                        │
│                  │ (Scoring Engine)│                        │
│                  └────────┬────────┘                        │
│                           ↓                                 │
│                  Individual Scores & Analysis               │
└────────────────────────────┬───────────────────────────────┘
                             ↓
┌─────────────────────────────────────────────────────────────┐
│            COMPARATIVE ANALYSIS                               │
│            (KimiK2 via OpenRouter)                           │
│                                                              │
│  • Ranking by Score           • Top 3 Opportunities         │
│  • Categorization             • Portfolio Fit               │
│  • Comparative Insights       • Recommendations             │
└────────────────────────────┬────────────────────────────────┘
                             ↓
┌─────────────────────────────────────────────────────────────┐
│                FINAL REPORT                                   │
│                                                              │
│  📄 Markdown File    +    📝 Notion Page                     │
│  (Local Save)              (Automated Upload)                │
└─────────────────────────────────────────────────────────────┘
```

---

## 🔍 Analysis Framework

### **8-Dimension Pitch Deck Extraction**

Each pitch deck is analyzed for:

1. **Company Basics**
   - Name, tagline, problem, solution
   - Unique value proposition

2. **Market Analysis**
   - TAM, SAM, SOM
   - Market trends and opportunity

3. **Business Model**
   - Revenue model and pricing
   - Customer acquisition strategy
   - Unit economics

4. **Traction & Metrics**
   - Current metrics (revenue, users, growth)
   - Milestones achieved
   - Customer testimonials

5. **Competitive Landscape**
   - Direct and indirect competitors
   - Competitive advantages
   - Barriers to entry

6. **Team**
   - Founders and key members
   - Experience and expertise
   - Advisory board

7. **Financials**
   - Financial projections
   - Funding history
   - Runway and use of funds

8. **Ask**
   - Funding amount requested
   - Valuation
   - Timeline

---

### **10-Dimension Scoring System**

Each startup is scored (0-10) on:

| Dimension | Weight | Description |
|-----------|--------|-------------|
| 1. Strategic Fit | 10% | Alignment with focus sectors/industries |
| 2. Stage Alignment | 10% | Match with preferred funding stage |
| 3. Market Opportunity | 10% | Market size and growth potential |
| 4. Competitive Position | 10% | Differentiation and defensibility |
| 5. Team Quality | 10% | Founder experience and expertise |
| 6. Business Model | 10% | Revenue model and unit economics |
| 7. Traction | 10% | Current metrics and momentum |
| 8. Financial Viability | 10% | Projections and capital efficiency |
| 9. Deal Terms | 10% | Valuation and investment fit |
| 10. Risks & Red Flags | 10% | Deal breakers and concerns |

**Total Score**: 0-100 points

---

### **Recommendation Categories**

- **Strong Pass** (80-100): High priority, schedule partner meeting
- **Pass** (60-79): Worth exploring, conduct due diligence
- **Maybe** (40-59): Borderline, need more information
- **No** (0-39): Does not meet investment criteria

---

## 🚀 Quick Start

### **1. Setup Environment**

```bash
# Install dependencies
pip install agno openai anthropic notion-client

# Configure .env file
cp .env.example .env
```

**Required Environment Variables:**
```bash
# OpenAI for analysis and embeddings
OPENAI_API_KEY=sk-proj-...

# OpenRouter for comparative analysis
OPENROUTER_API_KEY=sk-or-v1-...

# Notion integration
NOTION_API_KEY=ntn_...
INVESTMENT_THESIS_PAGE_ID=your_thesis_page_id
PITCH_RESULTS_PAGE_ID=your_results_page_id
```

---

### **2. Prepare Investment Thesis in Notion**

Create a Notion page with your investment criteria:

```markdown
# Our Investment Thesis

## Focus Areas
- B2B SaaS
- Fintech
- AI/ML applications in enterprise

## Stage Preference
- Seed to Series A
- $500K - $5M rounds

## Geographic Focus
- North America
- India (emerging markets)

## Key Metrics
- ARR > $100K (Seed)
- MoM Growth > 15%
- CAC Payback < 12 months

## Team Requirements
- Technical founder
- Prior startup experience preferred
- Domain expertise

## Deal Breakers
- Hardware-heavy businesses
- Regulatory-intensive industries
- Single-customer dependency
```

**Get the page ID from the URL:**
```
https://notion.so/Investment-Thesis-[PAGE_ID]
```

---

### **3. Add Pitch Decks**

```bash
# Create pitch decks folder (auto-created by script)
mkdir pitch_decks

# Add your pitch decks
# Name them with company names for easy identification
cp /path/to/decks/*.pdf pitch_decks/

# Example structure:
# pitch_decks/
#   ├── Acme_AI.pdf
#   ├── DataFlow_Solutions.pdf
#   ├── FinTech_Startup.pdf
#   └── ...
```

---

### **4. Run Analysis**

```bash
python pitch_deck_analyzer.py
```

**Interactive Flow:**
```
🎯 Pitch Deck Analyzer - Investment Thesis Alignment
============================================================

📋 Fetching Investment Thesis from Notion...
✅ Investment thesis loaded (1,245 characters)

📊 Loading 5 pitch decks...
✅ Added pitch deck: Acme_AI
✅ Added pitch deck: DataFlow_Solutions
✅ Added pitch deck: FinTech_Startup
✅ Added pitch deck: GreenTech_Ventures
✅ Added pitch deck: HealthAI_Platform

✅ Loaded 5 pitch decks
   Companies: Acme_AI, DataFlow_Solutions, FinTech_Startup, GreenTech_Ventures, HealthAI_Platform

------------------------------------------------------------
Analyze 5 pitch decks against thesis? (y/n): y

🚀 Starting Parallel Analysis
============================================================

🔍 Analyzing: Acme_AI
🔍 Analyzing: DataFlow_Solutions
🔍 Analyzing: FinTech_Startup
🔍 Analyzing: GreenTech_Ventures
🔍 Analyzing: HealthAI_Platform

✅ All Analyses Complete
============================================================

📊 Generating Comparative Report...

💾 Saving Results
============================================================
✅ Report saved to: investment_analysis_20251106_140530.md
✅ Report saved to Notion: your_results_page_id

🎉 Analysis Complete!
============================================================
📊 Analyzed: 5 startups
📄 Report: investment_analysis_20251106_140530.md
📝 Notion: https://notion.so/your_results_page_id
============================================================
```

---

## 📄 Sample Output Report

### **Executive Summary**

Analysis of 5 startups against investment thesis. **Top 3 opportunities identified:**

1. **Acme_AI** (Score: 87/100) - Strong Pass
2. **FinTech_Startup** (Score: 82/100) - Strong Pass
3. **DataFlow_Solutions** (Score: 74/100) - Pass

---

### **Rankings**

| Rank | Company | Score | Category | Recommendation |
|------|---------|-------|----------|----------------|
| 1 | Acme_AI | 87 | Strong Pass | Schedule partner meeting |
| 2 | FinTech_Startup | 82 | Strong Pass | Conduct due diligence |
| 3 | DataFlow_Solutions | 74 | Pass | Request more data |
| 4 | HealthAI_Platform | 58 | Maybe | Monitor progress |
| 5 | GreenTech_Ventures | 42 | No | Pass for now |

---

### **Individual Analysis: Acme_AI**

#### Scoring Breakdown
- Strategic Fit: 9/10
- Stage Alignment: 9/10
- Market Opportunity: 9/10
- Competitive Position: 8/10
- Team Quality: 10/10
- Business Model: 9/10
- Traction: 8/10
- Financial Viability: 9/10
- Deal Terms: 8/10
- Risks: 8/10

**Total: 87/100**

#### Key Strengths
1. Strong technical team with ML expertise
2. $2M ARR with 25% MoM growth
3. Clear competitive moat in enterprise AI

#### Key Concerns
1. Customer concentration (top 3 = 60% revenue)
2. High burn rate ($400K/month)
3. Competitive market with large players

#### Recommendation
**Strong Pass** - High alignment with thesis. Schedule partner meeting to discuss customer diversification strategy and competitive positioning.

---

## 🛠️ Advanced Configuration

### **Custom Scoring Weights**

Edit the `thesis_matcher` agent instructions to adjust scoring criteria based on your investment philosophy.

### **Additional Analysis Dimensions**

Add more evaluation criteria:
- ESG considerations
- Technology stack assessment
- Regulatory compliance
- International expansion potential

### **Batch Processing**

Process decks in batches for large deal flows:
```python
# Process 50 decks in batches of 10
batch_size = 10
for i in range(0, len(companies), batch_size):
    batch = companies[i:i+batch_size]
    results = await analyze_all_pitches(thesis, batch)
```

---

## 📊 Use Cases

### **1. Weekly Deal Flow Review**
- Add new pitch decks throughout the week
- Run batch analysis Friday morning
- Review rankings in partner meeting

### **2. Thesis Validation**
- Analyze past investments against current thesis
- Identify patterns in successful deals
- Refine investment criteria

### **3. Portfolio Fit Analysis**
- Compare new opportunities with portfolio
- Identify strategic additions
- Flag potential conflicts

### **4. Investment Committee Prep**
- Generate standardized reports
- Compare multiple rounds
- Track scoring over time

---

## 🔐 Security & Privacy

- ✅ Local processing of sensitive pitch decks
- ✅ Encrypted API communications
- ✅ No data retention by AI providers
- ✅ Notion integration uses official API
- ✅ Knowledge base stored locally

---

## 🚧 Roadmap

### **Coming Soon**
- [ ] Multi-round tracking (seed → series A)
- [ ] Email integration for deck submissions
- [ ] Automated due diligence workflows
- [ ] Portfolio company benchmarking
- [ ] Slack notifications for high-scoring decks

---

## 💡 Tips & Best Practices

### **For Best Results**

1. **Clear Investment Thesis**
   - Be specific about criteria
   - Include quantitative thresholds
   - Define deal breakers explicitly

2. **Consistent Pitch Deck Format**
   - Request standard slides
   - Use deck templates
   - Include key metrics upfront

3. **Regular Reviews**
   - Run analysis weekly
   - Track score trends
   - Refine thesis quarterly

4. **Team Alignment**
   - Share Notion reports
   - Discuss scoring methodology
   - Calibrate together

---

## 🤝 Contributing

Have ideas for improvements? Want to add features?

1. Fork the repository
2. Create feature branch
3. Submit pull request

---

## 📞 Support

Need help? Reach out:
- 📧 Email: support@example.com
- 💬 Slack: #pitch-analyzer
- 📚 Docs: docs.example.com

---

**Happy Investing! 🚀**

---

**Last Updated**: November 6, 2025  
**Version**: 1.0.0  
**Status**: Production Ready ✅
