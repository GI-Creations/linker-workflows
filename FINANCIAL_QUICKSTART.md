# Financial Analyzer - Quick Start Guide 🚀

Get financial analysis running in 3 minutes!

---

## ⚡ Setup (1 minute)

### **Install Dependencies**
```bash
pip install llama-index numpy
```

Note: `voyageai` and `agno` are already installed!

---

## 📄 Add Documents (30 seconds)

```bash
# Add your financial PDFs to the folder
cp /path/to/annual_report.pdf financial_documents/
cp /path/to/quarterly_results.pdf financial_documents/
```

**What to add**:
- Annual reports (10-K)
- Quarterly earnings (10-Q)
- Investor presentations
- Any PDF financial document

---

## 🚀 Run Analysis (30 seconds)

```bash
python financial_analyzer.py
```

**Follow the prompts**:
1. Enter company name
2. Select analysis type (1-4)
3. Wait for results

---

## 📊 Example Run

```
💼 Financial Analysis System
======================================================================

📚 Loading 2 financial documents...
📄 Parsing: BlackRock_Annual_Report.pdf
   ✅ Extracted 85 chunks
📄 Parsing: Q1_Results.pdf
   ✅ Extracted 42 chunks

✅ Loaded documents for analysis

Enter company name to analyze: BlackRock

Select analyses to run:
1. Sector-Specific Metrics (Asset Management KPIs)
2. Growth & Profitability Analysis
3. General Financial Analysis
4. All Three (Comprehensive Report)

Enter choice (1-4): 4

🚀 Analyzing: BlackRock
======================================================================
🎯 Running Sector Metrics Analysis...
📈 Running Growth & Profitability Analysis...
🔍 Running General Financial Analysis...
📊 Synthesizing Comprehensive Report...

✅ Report saved: financial_analysis_BlackRock_20251106_151430.md

🎉 Analysis Complete!
```

---

## 📋 What You Get

### **Comprehensive Report with**:

1. **Executive Summary**
   - Key findings
   - Overall rating
   - Investment recommendation

2. **Sector Metrics Dashboard**
   - AUM breakdown: $10.5T (+12% YoY)
   - Fee revenue: $16.2B
   - Client metrics: 98% retention
   - Performance: 72% outperforming

3. **Growth & Profitability**
   - Revenue growth: +8% YoY
   - Operating margin: 42%
   - ROE: 18%
   - Free cash flow: $5.2B

4. **Financial Health Scorecard**
   - Liquidity: 9/10
   - Profitability: 10/10
   - Growth: 9/10
   - Overall: 9.3/10

5. **Investment Recommendation**
   - Rating: Strong Buy
   - Target price
   - Key catalysts
   - Risk factors

---

## 🎯 Three Analysis Types

### **1. Sector-Specific Metrics** (Workflow 1)
Perfect for: Asset managers, financial services

**Extracts**:
- Assets Under Management (AUM)
- Fee structures and revenue
- Client concentration
- Investment performance
- Product mix (active/passive)
- Operational efficiency

**Use when**: You need deep sector KPIs

---

### **2. Growth & Profitability** (Workflow 2)
Perfect for: Performance analysis

**Analyzes**:
- Revenue growth trends
- All margin types
- Return metrics (ROE, ROA, ROIC)
- Cash flow generation
- Efficiency ratios

**Use when**: You need profit/growth focus

---

### **3. General Financial Analysis** (Workflow 3)
Perfect for: Holistic assessment

**Covers**:
- Financial health (liquidity, solvency)
- Valuation multiples
- SWOT analysis
- Competitive positioning
- Risk assessment

**Use when**: You need comprehensive view

---

### **4. All Three** (Recommended!)
**Best for**: Complete analysis

Runs all three workflows + synthesis agent  
**Output**: Executive-ready comprehensive report  
**Time**: 3-5 minutes

---

## 💡 Pro Tips

### **Better Results**
1. ✅ Add multiple documents (2+ reports)
2. ✅ Include different time periods
3. ✅ Use text-based PDFs (not scans)
4. ✅ Add investor presentations for context

### **Analysis Selection**
- **Quick screening**: Option 1 or 2 (1 min)
- **Deep dive**: Option 4 (3-5 min)
- **Monitoring**: Run monthly on new reports

### **Document Naming**
Name files clearly for better organization:
- ✅ `BlackRock_2024_Annual.pdf`
- ✅ `Q1_2025_Results.pdf`
- ❌ `report (1).pdf`

---

## 🔧 Technology Highlights

### **LlamaIndex Parser**
- Intelligent document chunking
- Preserves structure
- Handles large reports

### **Voyage AI Embeddings**
- `voyage-finance-2` model
- Optimized for financial docs
- Better than generic embeddings

### **Knowledge Base**
- Semantic search
- Context-aware retrieval
- Fast and accurate

---

## 📁 Sample Documents

Works with any financial PDF:
- 10-K Annual Reports
- 10-Q Quarterly Reports
- Earnings Presentations
- Investor Day Materials
- Earnings Call Transcripts
- Credit Reports
- Research Reports

---

## 🆘 Troubleshooting

### **"No documents found"**
```bash
# Check folder
ls financial_documents/

# Add PDFs
cp your_report.pdf financial_documents/
```

### **"Error parsing document"**
- Ensure PDF is text-based (not scanned image)
- Check file isn't corrupted
- Try a different PDF

### **"Import error"**
```bash
# Install missing packages
pip install llama-index numpy voyageai
```

---

## 📚 Full Documentation

See `FINANCIAL_ANALYZER_README.md` for:
- Complete feature list
- Sample output reports
- Advanced configuration
- All metrics explained

---

## 🎉 You're Ready!

1. ✅ Dependencies installed
2. ✅ Voyage API key configured
3. ✅ Financial documents folder created
4. ✅ Ready to analyze!

**Just add your PDFs and run!**

---

**Questions?** Check the full README or the code comments.

**Happy Analyzing! 💼📊**
