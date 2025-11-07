"""
Financial Analysis System for Asset Management & Financial Services

Three Specialized Workflows:
1. Sector-Specific Metrics Extraction (Asset Management KPIs)
2. Growth & Profitability Analysis
3. General Financial Analysis

Features:
- LlamaIndex for document parsing
- Voyage AI for embeddings
- Knowledge base for financial documents
- Specialized agents for each workflow
- Comprehensive metric extraction
"""

import os
import asyncio
from pathlib import Path
from dotenv import load_dotenv
from typing import List, Dict
from datetime import datetime

# Agno Framework
from agno.agent import Agent
from agno.team import Team
from agno.workflow import Workflow, Step, StepInput, StepOutput
from agno.models.openai import OpenAIChat
from agno.models.openrouter import OpenRouter
from agno.knowledge import Knowledge
from agno.vectordb.lancedb import LanceDb, SearchType

# LlamaIndex for parsing
from llama_index.core import SimpleDirectoryReader, Document
from llama_index.core.node_parser import SentenceSplitter

# Voyage AI for embeddings
import voyageai

load_dotenv()

# =====================================================
# CONFIGURATION
# =====================================================

VOYAGE_API_KEY = os.getenv("VOYAGE_API_KEY")
FINANCIAL_DOCS_DIR = Path("financial_documents")
FINANCIAL_DOCS_DIR.mkdir(parents=True, exist_ok=True)

# Initialize Voyage AI client
voyage_client = voyageai.Client(api_key=VOYAGE_API_KEY)

# =====================================================
# CUSTOM VOYAGE EMBEDDER FOR AGNO
# =====================================================

class VoyageEmbedder:
    """Custom Voyage AI embedder for Agno Knowledge Base"""
    
    def __init__(self, model: str = "voyage-finance-2", dimensions: int = 1024):
        self.model = model
        self.dimensions = dimensions
        self.client = voyageai.Client(api_key=VOYAGE_API_KEY)
    
    def get_embedding(self, text: str) -> List[float]:
        """Get embedding for a single text"""
        result = self.client.embed([text], model=self.model)
        return result.embeddings[0]
    
    def get_embeddings(self, texts: List[str]) -> List[List[float]]:
        """Get embeddings for multiple texts"""
        # Voyage has batch limits, so we'll process in chunks
        batch_size = 128
        all_embeddings = []
        
        for i in range(0, len(texts), batch_size):
            batch = texts[i:i + batch_size]
            result = self.client.embed(batch, model=self.model, input_type="document")
            all_embeddings.extend(result.embeddings)
        
        return all_embeddings

# =====================================================
# LLAMAINDEX DOCUMENT PARSER
# =====================================================

class LlamaIndexParser:
    """Parse documents using LlamaIndex"""
    
    def __init__(self, chunk_size: int = 2000, chunk_overlap: int = 200):
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self.splitter = SentenceSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
        )
    
    async def parse_document(self, file_path: str) -> List[Dict]:
        """Parse a document and return chunks with metadata"""
        print(f"📄 Parsing: {Path(file_path).name}")
        
        # Load document using LlamaIndex
        documents = SimpleDirectoryReader(
            input_files=[file_path]
        ).load_data()
        
        # Split into chunks
        chunks = []
        for doc in documents:
            nodes = self.splitter.get_nodes_from_documents([doc])
            
            for i, node in enumerate(nodes):
                chunks.append({
                    "content": node.get_content(),
                    "metadata": {
                        "source": file_path,
                        "chunk_id": i,
                        "file_name": Path(file_path).name,
                        "total_chunks": len(nodes),
                    }
                })
        
        print(f"   ✅ Extracted {len(chunks)} chunks")
        return chunks

# =====================================================
# KNOWLEDGE BASE WITH VOYAGE EMBEDDINGS
# =====================================================

# Note: Agno's Knowledge class expects an embedder with specific interface
# We'll use a simpler approach with LanceDB directly for Voyage embeddings

print("🔧 Initializing Financial Knowledge Base with Voyage AI embeddings...")

# We'll create a custom knowledge base handler
class FinancialKnowledgeBase:
    """Knowledge base for financial documents with Voyage embeddings"""
    
    def __init__(self, table_name: str = "financial_docs"):
        self.table_name = table_name
        self.parser = LlamaIndexParser(chunk_size=2000, chunk_overlap=200)
        self.embedder = VoyageEmbedder(model="voyage-finance-2", dimensions=1024)
        self.documents = []
        
    async def add_document(self, file_path: str, doc_type: str = "general"):
        """Add a document to the knowledge base"""
        chunks = await self.parser.parse_document(file_path)
        
        for chunk in chunks:
            chunk["metadata"]["doc_type"] = doc_type
            chunk["metadata"]["added_at"] = datetime.now().isoformat()
            self.documents.append(chunk)
        
        print(f"✅ Added {len(chunks)} chunks from {Path(file_path).name}")
    
    def search(self, query: str, top_k: int = 5, doc_type: str = None) -> List[Dict]:
        """Search the knowledge base"""
        if not self.documents:
            return []
        
        # Get query embedding
        query_embedding = self.embedder.get_embedding(query)
        
        # Get embeddings for all documents
        doc_texts = [doc["content"] for doc in self.documents]
        doc_embeddings = self.embedder.get_embeddings(doc_texts)
        
        # Calculate cosine similarity
        import numpy as np
        
        def cosine_similarity(a, b):
            return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))
        
        # Score all documents
        scores = []
        for i, doc_emb in enumerate(doc_embeddings):
            score = cosine_similarity(query_embedding, doc_emb)
            
            # Filter by doc_type if specified
            if doc_type and self.documents[i]["metadata"].get("doc_type") != doc_type:
                continue
            
            scores.append((score, i))
        
        # Sort by score and get top k
        scores.sort(reverse=True)
        top_results = scores[:top_k]
        
        return [
            {
                "content": self.documents[idx]["content"],
                "score": score,
                "metadata": self.documents[idx]["metadata"]
            }
            for score, idx in top_results
        ]

# Initialize knowledge base
financial_kb = FinancialKnowledgeBase()

# =====================================================
# WORKFLOW 1: SECTOR-SPECIFIC METRICS EXTRACTION
# =====================================================

sector_metrics_agent = Agent(
    name="Asset Management Metrics Specialist",
    role="Extract sector-specific KPIs for asset management and financial services",
    model=OpenAIChat(id="gpt-4o"),
    instructions=[
        "You are an expert in asset management and financial services sector analysis.",
        "",
        "Extract and analyze these SECTOR-SPECIFIC METRICS:",
        "",
        "📊 ASSET MANAGEMENT METRICS:",
        "",
        "1. Assets Under Management (AUM):",
        "   - Total AUM and breakdown by asset class",
        "   - Net flows (inflows - outflows)",
        "   - Market performance impact on AUM",
        "   - AUM growth rate (YoY, QoQ)",
        "",
        "2. Fee Structure & Revenue:",
        "   - Management fees (% of AUM)",
        "   - Performance fees",
        "   - Average fee rate (basis points)",
        "   - Fee revenue trends",
        "",
        "3. Client Metrics:",
        "   - Number of clients (institutional vs retail)",
        "   - Client concentration (top 10 clients %)",
        "   - Client retention rate",
        "   - Average account size",
        "",
        "4. Investment Performance:",
        "   - Funds outperforming benchmark (%)",
        "   - Average alpha generated",
        "   - Sharpe ratio by fund category",
        "   - Assets in top quartile performers",
        "",
        "5. Product Mix:",
        "   - Active vs passive management (%)",
        "   - Equity, fixed income, alternatives breakdown",
        "   - Number of funds/strategies",
        "   - New product launches",
        "",
        "🏦 FINANCIAL SERVICES METRICS:",
        "",
        "1. Wealth Management:",
        "   - Client assets under advisement",
        "   - Number of advisors",
        "   - Assets per advisor",
        "   - Revenue per advisor",
        "",
        "2. Banking Metrics (if applicable):",
        "   - Net Interest Margin (NIM)",
        "   - Loan-to-deposit ratio",
        "   - Non-performing loans (NPL) ratio",
        "   - Provision coverage ratio",
        "",
        "3. Capital Markets:",
        "   - Trading volumes",
        "   - Market share by product",
        "   - Deal pipeline",
        "",
        "4. Operational Efficiency:",
        "   - Cost-to-income ratio",
        "   - Technology spend as % of revenue",
        "   - Employees per $B AUM",
        "",
        "5. Regulatory & Risk:",
        "   - Capital adequacy ratios",
        "   - Risk-weighted assets",
        "   - Compliance costs",
        "",
        "Format output as structured data with:",
        "- Metric name",
        "- Current value",
        "- Previous period value",
        "- % change",
        "- Benchmark/industry average (if available)",
        "- Analysis and insights",
    ],
    markdown=True,
)

# =====================================================
# WORKFLOW 2: GROWTH & PROFITABILITY ANALYSIS
# =====================================================

growth_profitability_agent = Agent(
    name="Growth & Profitability Analyst",
    role="Analyze growth drivers and profitability metrics",
    model=OpenAIChat(id="gpt-4o"),
    instructions=[
        "You are an expert financial analyst focused on growth and profitability metrics.",
        "",
        "Analyze these GROWTH METRICS:",
        "",
        "📈 REVENUE GROWTH:",
        "1. Total Revenue Growth (YoY, QoQ, CAGR)",
        "2. Organic vs Inorganic Growth",
        "3. Revenue by Business Segment",
        "4. Geographic Revenue Mix",
        "5. Recurring vs Non-Recurring Revenue",
        "",
        "📊 BUSINESS EXPANSION:",
        "1. New Client Acquisition Rate",
        "2. Market Share Trends",
        "3. Product/Service Expansion",
        "4. Geographic Expansion",
        "5. M&A Activity and Integration",
        "",
        "💰 PROFITABILITY METRICS:",
        "",
        "1. MARGINS:",
        "   - Gross Margin",
        "   - Operating Margin (EBIT)",
        "   - Net Profit Margin",
        "   - EBITDA Margin",
        "   - Margin trends and drivers",
        "",
        "2. RETURNS:",
        "   - Return on Equity (ROE)",
        "   - Return on Assets (ROA)",
        "   - Return on Invested Capital (ROIC)",
        "   - Economic Value Added (EVA)",
        "",
        "3. EFFICIENCY RATIOS:",
        "   - Asset Turnover",
        "   - Receivables Turnover",
        "   - Operating Leverage",
        "   - Compensation Ratio",
        "",
        "4. CASH GENERATION:",
        "   - Operating Cash Flow",
        "   - Free Cash Flow",
        "   - Cash Conversion Cycle",
        "   - Dividend Payout Ratio",
        "",
        "5. EARNINGS QUALITY:",
        "   - Earnings Growth vs Cash Flow Growth",
        "   - Accruals Ratio",
        "   - One-time Items Impact",
        "",
        "Provide:",
        "- Historical trends (3-5 years)",
        "- Peer comparison",
        "- Key growth drivers and risks",
        "- Profitability improvement opportunities",
        "- Forward-looking projections (if available)",
    ],
    markdown=True,
)

# =====================================================
# WORKFLOW 3: GENERAL FINANCIAL ANALYSIS
# =====================================================

general_analysis_agent = Agent(
    name="General Financial Analyst",
    role="Comprehensive financial analysis and strategic assessment",
    model=OpenAIChat(id="gpt-4o"),
    instructions=[
        "You are a comprehensive financial analyst providing holistic company assessment.",
        "",
        "Conduct GENERAL FINANCIAL ANALYSIS covering:",
        "",
        "📋 COMPANY OVERVIEW:",
        "1. Business Model and Strategy",
        "2. Competitive Positioning",
        "3. Market Environment",
        "4. Recent Developments",
        "",
        "💵 FINANCIAL HEALTH:",
        "",
        "1. Liquidity:",
        "   - Current Ratio",
        "   - Quick Ratio",
        "   - Cash Position",
        "   - Working Capital",
        "",
        "2. Solvency:",
        "   - Debt-to-Equity",
        "   - Interest Coverage",
        "   - Debt Service Coverage",
        "   - Credit Ratings",
        "",
        "3. Valuation:",
        "   - P/E Ratio",
        "   - Price-to-Book",
        "   - EV/EBITDA",
        "   - Dividend Yield",
        "",
        "📊 STRATEGIC ANALYSIS:",
        "",
        "1. SWOT Analysis:",
        "   - Strengths",
        "   - Weaknesses",
        "   - Opportunities",
        "   - Threats",
        "",
        "2. Competitive Advantages:",
        "   - Market Position",
        "   - Brand Strength",
        "   - Technology/Innovation",
        "   - Client Relationships",
        "",
        "3. Management Assessment:",
        "   - Leadership Team",
        "   - Corporate Governance",
        "   - Capital Allocation",
        "   - ESG Initiatives",
        "",
        "⚠️ RISK ASSESSMENT:",
        "1. Market Risks",
        "2. Regulatory Risks",
        "3. Operational Risks",
        "4. Technology Risks",
        "5. Reputational Risks",
        "",
        "🎯 INVESTMENT PERSPECTIVE:",
        "1. Investment Highlights",
        "2. Key Concerns",
        "3. Catalysts (positive/negative)",
        "4. Recommendation Framework",
        "",
        "Provide balanced, data-driven analysis with clear recommendations.",
    ],
    markdown=True,
)

# =====================================================
# SYNTHESIS & REPORTING AGENT
# =====================================================

synthesis_agent = Agent(
    name="Financial Report Synthesizer",
    role="Synthesize all analyses into comprehensive report",
    model=OpenRouter(id="openai/gpt-4o"),
    instructions=[
        "You synthesize multiple financial analyses into a cohesive executive report.",
        "",
        "Create a comprehensive report with:",
        "",
        "1. EXECUTIVE SUMMARY",
        "   - Key findings from all analyses",
        "   - Investment thesis",
        "   - Recommendation",
        "",
        "2. SECTOR METRICS DASHBOARD",
        "   - Critical KPIs at a glance",
        "   - Red/Yellow/Green status indicators",
        "",
        "3. GROWTH & PROFITABILITY ASSESSMENT",
        "   - Growth trajectory",
        "   - Margin trends",
        "   - Cash generation",
        "",
        "4. FINANCIAL HEALTH SCORECARD",
        "   - Liquidity: X/10",
        "   - Profitability: X/10",
        "   - Growth: X/10",
        "   - Risk Management: X/10",
        "",
        "5. COMPETITIVE POSITIONING",
        "   - Rank vs peers",
        "   - Unique advantages",
        "",
        "6. KEY TAKEAWAYS",
        "   - Top 3 Strengths",
        "   - Top 3 Concerns",
        "   - Investment Recommendation",
        "",
        "Use tables, charts references, and clear formatting for easy reading.",
    ],
    markdown=True,
)

# =====================================================
# HELPER FUNCTIONS
# =====================================================

async def add_financial_document(file_path: str, doc_type: str = "general"):
    """Add a financial document to the knowledge base"""
    await financial_kb.add_document(file_path, doc_type)

async def load_all_documents():
    """Load all documents from financial_documents folder"""
    files = list(FINANCIAL_DOCS_DIR.glob("*.pdf"))
    
    if not files:
        print(f"⚠️  No documents found in {FINANCIAL_DOCS_DIR}")
        return []
    
    print(f"\n📚 Loading {len(files)} financial documents...")
    print("-" * 60)
    
    for pdf_file in files:
        # Determine doc type from filename or user input
        doc_type = "general"
        if "annual" in pdf_file.name.lower() or "report" in pdf_file.name.lower():
            doc_type = "annual_report"
        elif "quarter" in pdf_file.name.lower() or "q1" in pdf_file.name.lower() or "q2" in pdf_file.name.lower():
            doc_type = "quarterly_report"
        elif "presentation" in pdf_file.name.lower():
            doc_type = "investor_presentation"
        
        await add_financial_document(str(pdf_file), doc_type)
    
    return [f.stem for f in files]

# =====================================================
# WORKFLOW EXECUTION
# =====================================================

async def run_sector_metrics_analysis(company_name: str) -> str:
    """Run Workflow 1: Sector-Specific Metrics"""
    print("\n🎯 Running Sector Metrics Analysis...")
    
    # Search knowledge base for relevant content
    search_results = financial_kb.search(
        f"asset management metrics KPIs fees AUM performance {company_name}",
        top_k=10
    )
    
    context = "\n\n".join([r["content"] for r in search_results])
    
    prompt = f"""
    Analyze the following financial documents for {company_name} and extract all sector-specific metrics for asset management and financial services.
    
    Documents:
    {context}
    
    Extract and organize all relevant metrics following the structured format.
    """
    
    result = await sector_metrics_agent.arun(prompt)
    return result.content

async def run_growth_profitability_analysis(company_name: str) -> str:
    """Run Workflow 2: Growth & Profitability"""
    print("\n📈 Running Growth & Profitability Analysis...")
    
    search_results = financial_kb.search(
        f"revenue growth profitability margins ROE ROIC cash flow {company_name}",
        top_k=10
    )
    
    context = "\n\n".join([r["content"] for r in search_results])
    
    prompt = f"""
    Analyze the growth and profitability metrics for {company_name} based on these documents.
    
    Documents:
    {context}
    
    Provide comprehensive growth and profitability analysis with trends and insights.
    """
    
    result = await growth_profitability_agent.arun(prompt)
    return result.content

async def run_general_analysis(company_name: str) -> str:
    """Run Workflow 3: General Financial Analysis"""
    print("\n🔍 Running General Financial Analysis...")
    
    search_results = financial_kb.search(
        f"financial health liquidity solvency valuation strategy risks {company_name}",
        top_k=10
    )
    
    context = "\n\n".join([r["content"] for r in search_results])
    
    prompt = f"""
    Conduct comprehensive general financial analysis for {company_name}.
    
    Documents:
    {context}
    
    Provide holistic assessment including financial health, strategic positioning, and investment perspective.
    """
    
    result = await general_analysis_agent.arun(prompt)
    return result.content

async def synthesize_reports(company_name: str, sector_report: str, growth_report: str, general_report: str) -> str:
    """Synthesize all reports into comprehensive output"""
    print("\n📊 Synthesizing Comprehensive Report...")
    
    prompt = f"""
    Synthesize the following three analyses for {company_name} into a comprehensive executive report:
    
    --- SECTOR METRICS ANALYSIS ---
    {sector_report}
    
    --- GROWTH & PROFITABILITY ANALYSIS ---
    {growth_report}
    
    --- GENERAL FINANCIAL ANALYSIS ---
    {general_report}
    
    Create a cohesive, executive-ready report with clear recommendations.
    """
    
    result = await synthesis_agent.arun(prompt)
    return result.content

# =====================================================
# MAIN EXECUTION
# =====================================================

async def main():
    """Main execution flow"""
    
    print("\n" + "="*70)
    print("💼 Financial Analysis System - Asset Management & Financial Services")
    print("="*70)
    print("\n🔧 Powered by LlamaIndex (parsing) + Voyage AI (embeddings)")
    print("-" * 70)
    
    # Load documents
    companies = await load_all_documents()
    
    if not companies:
        print("\n❌ No financial documents found!")
        print(f"   Add PDF files to: {FINANCIAL_DOCS_DIR}")
        print("   Examples: Annual reports, quarterly reports, investor presentations")
        return
    
    print(f"\n✅ Loaded documents for analysis")
    
    # Check if running in auto mode (via API)
    auto_mode = os.getenv('WORKFLOW_AUTO_MODE') == '1'
    
    # Get company name
    print("\n" + "-" * 70)
    if auto_mode:
        # Auto mode: use default or first company found in documents
        company_name = "Financial Company"
        print(f"Auto mode: Analyzing {company_name}")
    else:
        company_name = input("Enter company name to analyze: ").strip()
        if not company_name:
            company_name = "Target Company"
    
    # Select workflows
    print("\n" + "-" * 70)
    if auto_mode:
        # Auto mode: run all analyses
        choice = "4"
        print("Auto mode: Running all analyses (Comprehensive Report)")
    else:
        print("Select analyses to run:")
        print("1. Sector-Specific Metrics (Asset Management KPIs)")
        print("2. Growth & Profitability Analysis")
        print("3. General Financial Analysis")
        print("4. All Three (Comprehensive Report)")
        
        choice = input("\nEnter choice (1-4): ").strip()
    
    # Run selected workflows
    print("\n" + "="*70)
    print(f"🚀 Analyzing: {company_name}")
    print("="*70)
    
    sector_report = ""
    growth_report = ""
    general_report = ""
    
    if choice in ["1", "4"]:
        sector_report = await run_sector_metrics_analysis(company_name)
    
    if choice in ["2", "4"]:
        growth_report = await run_growth_profitability_analysis(company_name)
    
    if choice in ["3", "4"]:
        general_report = await run_general_analysis(company_name)
    
    # Synthesize if all three were run
    if choice == "4":
        final_report = await synthesize_reports(company_name, sector_report, growth_report, general_report)
    else:
        final_report = sector_report + growth_report + general_report
    
    # Save report
    print("\n" + "="*70)
    print("💾 Saving Analysis Report")
    print("="*70)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_file = f"financial_analysis_{company_name.replace(' ', '_')}_{timestamp}.md"
    
    with open(report_file, 'w', encoding='utf-8') as f:
        f.write(f"# Financial Analysis Report: {company_name}\n")
        f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        f.write(f"---\n\n")
        f.write(final_report)
    
    print(f"✅ Report saved: {report_file}")
    
    # Display summary
    print("\n" + "="*70)
    print("🎉 Analysis Complete!")
    print("="*70)
    print(f"📊 Company: {company_name}")
    print(f"📄 Report: {report_file}")
    print(f"🔍 Workflows executed: {choice}")
    print("="*70 + "\n")

if __name__ == "__main__":
    """
    Setup Instructions:
    
    1. Install dependencies:
       pip install agno openai llama-index voyageai
    
    2. Set environment variables:
       OPENAI_API_KEY=your_key
       OPENROUTER_API_KEY=your_key
       VOYAGE_API_KEY=your_key
    
    3. Add financial documents to financial_documents/:
       - Annual reports
       - Quarterly reports
       - Investor presentations
       - Any PDF financial documents
    
    4. Run analysis:
       python financial_analyzer.py
    """
    
    asyncio.run(main())
