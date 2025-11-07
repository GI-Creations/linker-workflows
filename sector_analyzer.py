"""
Financial Services Sector Report Generator

Analyzes multiple companies and generates comprehensive sector report
with comparative analysis, trends, and investment recommendations
"""

import os
import asyncio
from pathlib import Path
from dotenv import load_dotenv
from datetime import datetime

from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.models.openrouter import OpenRouter

# Import from financial_analyzer
import sys
sys.path.append(str(Path(__file__).parent))
from financial_analyzer import (
    financial_kb,
    load_all_documents,
    run_sector_metrics_analysis,
    run_growth_profitability_analysis,
    run_general_analysis
)

load_dotenv()

# =====================================================
# SECTOR ANALYSIS AGENT
# =====================================================

sector_analyst = Agent(
    name="Financial Services Sector Analyst",
    role="Comprehensive sector analysis and investment research",
    model=OpenRouter(id="openai/gpt-4o"),
    instructions=[
        "You are a senior equity research analyst specializing in the financial services sector.",
        "Your reports are read by institutional investors, portfolio managers, and investment committees.",
        "",
        "Write in an EXPRESSIVE, ARTICULATE, and INSIGHTFUL style:",
        "",
        "✍️ WRITING STYLE:",
        "- Use vivid, precise language that brings data to life",
        "- Craft compelling narratives around numbers",
        "- Balance quantitative rigor with qualitative insights",
        "- Use analogies and comparisons to illustrate points",
        "- Write with conviction while acknowledging uncertainties",
        "",
        "📊 ANALYTICAL DEPTH:",
        "- Go beyond surface-level metrics to uncover underlying dynamics",
        "- Connect dots between different data points",
        "- Identify inflection points and trend changes",
        "- Explain the 'why' behind the numbers",
        "- Provide forward-looking perspective",
        "",
        "🎯 SECTOR REPORT STRUCTURE:",
        "",
        "1. EXECUTIVE SUMMARY (The Big Picture)",
        "   - Sector thesis in 3-4 compelling paragraphs",
        "   - Key investment themes",
        "   - Top picks and avoid list",
        "",
        "2. SECTOR LANDSCAPE",
        "   - Market structure and competitive dynamics",
        "   - Regulatory environment and impact",
        "   - Macroeconomic tailwinds/headwinds",
        "   - Technology disruption and innovation",
        "",
        "3. COMPARATIVE COMPANY ANALYSIS",
        "   - Side-by-side metrics comparison",
        "   - Relative positioning and market share",
        "   - Competitive advantages analysis",
        "   - Management quality assessment",
        "",
        "4. SECTOR METRICS DEEP DIVE",
        "   - Asset quality trends (NPAs, provisions)",
        "   - Growth metrics (AUM, disbursements, book growth)",
        "   - Profitability analysis (NIMs, ROAs, ROEs)",
        "   - Efficiency ratios (cost-to-income, opex ratios)",
        "   - Capital adequacy and leverage",
        "",
        "5. GROWTH & PROFITABILITY TRENDS",
        "   - Historical performance (3-5 years)",
        "   - Margin evolution and drivers",
        "   - Return profile comparison",
        "   - Cash generation and capital allocation",
        "",
        "6. RISK ASSESSMENT",
        "   - Credit risk (asset quality, concentration)",
        "   - Funding risk (ALM, liquidity)",
        "   - Regulatory risk",
        "   - Macroeconomic sensitivity",
        "   - Operational and technology risks",
        "",
        "7. VALUATION FRAMEWORK",
        "   - P/B and P/E multiples comparison",
        "   - ROE vs Cost of Equity spread",
        "   - Growth-adjusted valuations",
        "   - Relative value opportunities",
        "",
        "8. INVESTMENT RECOMMENDATIONS",
        "   - Ranking: Strong Buy / Buy / Hold / Reduce / Sell",
        "   - Target prices and upside potential",
        "   - Investment rationale for each company",
        "   - Portfolio construction suggestions",
        "   - Risk-reward assessment",
        "",
        "9. CATALYSTS & TRIGGERS",
        "   - Positive catalysts to watch",
        "   - Potential negative triggers",
        "   - Key events and milestones",
        "   - Earnings expectations",
        "",
        "10. CONCLUSION & OUTLOOK",
        "    - Sector outlook (12-18 months)",
        "    - Key themes to monitor",
        "    - Final investment perspective",
        "",
        "💡 RESEARCH QUALITY:",
        "- Support every claim with data",
        "- Use tables, charts references, and visual aids",
        "- Provide historical context",
        "- Include peer benchmarks",
        "- Cite specific examples and case studies",
        "",
        "🎨 MAKE IT COMPELLING:",
        "- Start sections with strong opening statements",
        "- Use subheadings to guide readers",
        "- Highlight key insights in bold",
        "- Use bullet points for clarity",
        "- End sections with clear takeaways",
        "",
        "Remember: Your goal is to provide actionable intelligence that helps investors",
        "make informed decisions. Be thorough, be insightful, be compelling.",
    ],
    markdown=True,
)

# =====================================================
# MAIN SECTOR ANALYSIS
# =====================================================

async def analyze_company_comprehensive(company_name: str) -> dict:
    """Run all three workflows for a company"""
    print(f"\n{'='*70}")
    print(f"📊 Analyzing: {company_name}")
    print(f"{'='*70}")
    
    sector_report = await run_sector_metrics_analysis(company_name)
    growth_report = await run_growth_profitability_analysis(company_name)
    general_report = await run_general_analysis(company_name)
    
    return {
        "company": company_name,
        "sector_metrics": sector_report,
        "growth_profitability": growth_report,
        "general_analysis": general_report
    }

async def generate_sector_report(company_analyses: list) -> str:
    """Generate comprehensive sector report"""
    
    print(f"\n{'='*70}")
    print("📈 Generating Comprehensive Sector Report")
    print(f"{'='*70}\n")
    
    # Compile all analyses
    combined_data = "\n\n" + "="*70 + "\n\n"
    
    for analysis in company_analyses:
        combined_data += f"## {analysis['company']} - COMPLETE ANALYSIS\n\n"
        combined_data += f"### SECTOR-SPECIFIC METRICS\n{analysis['sector_metrics']}\n\n"
        combined_data += f"### GROWTH & PROFITABILITY\n{analysis['growth_profitability']}\n\n"
        combined_data += f"### GENERAL FINANCIAL ANALYSIS\n{analysis['general_analysis']}\n\n"
        combined_data += "="*70 + "\n\n"
    
    # Generate sector report
    prompt = f"""
    You are analyzing the Indian Financial Services / NBFC sector.
    
    Below are comprehensive analyses of multiple companies in the sector:
    
    {combined_data}
    
    Generate a COMPREHENSIVE, EXPRESSIVE, and ARTICULATE sector research report that:
    
    1. Synthesizes insights across all companies
    2. Identifies sector-wide trends and patterns
    3. Compares and contrasts company performances
    4. Provides clear investment recommendations
    5. Offers forward-looking perspective
    
    Write as a senior equity research analyst would - with depth, insight, and conviction.
    Make the report compelling and actionable for institutional investors.
    
    Use specific data points, create comparison tables, and provide clear rankings.
    """
    
    result = await sector_analyst.arun(prompt)
    return result.content

async def main():
    """Main execution"""
    
    print("\n" + "="*70)
    print("📊 FINANCIAL SERVICES SECTOR ANALYSIS")
    print("="*70)
    print("\n🔬 Comprehensive Multi-Company Analysis")
    print("   Powered by LlamaIndex + Voyage AI + GPT-4o")
    print("   🚀 PARALLEL PROCESSING ENABLED\n")
    print("-"*70)
    
    # Load documents
    print("\n📚 Loading financial documents...")
    companies = await load_all_documents()
    
    if not companies:
        print("\n❌ No documents found!")
        return
    
    # Identify companies from filenames
    company_list = []
    for doc_name in companies:
        # Extract company name from filename
        if "SHRIRAMFIN" in doc_name.upper():
            company_list.append("Shriram Finance")
        elif "MMFIN" in doc_name.upper() or "M&MFIN" in doc_name.upper():
            company_list.append("Mahindra & Mahindra Financial Services")
        elif "CREDITACC" in doc_name.upper():
            company_list.append("CreditAccess Grameen")
        elif "POONAWALLA" in doc_name.upper():
            company_list.append("Poonawalla Fincorp")
    
    # Remove duplicates
    company_list = list(set(company_list))
    
    print(f"\n✅ Identified {len(company_list)} companies for analysis:")
    for i, company in enumerate(company_list, 1):
        print(f"   {i}. {company}")
    
    # Confirm
    print("\n" + "-"*70)
    
    # Check if running in auto mode (via API)
    auto_mode = os.getenv('WORKFLOW_AUTO_MODE') == '1'
    
    if auto_mode:
        proceed = 'y'
        print(f"Auto mode: Analyzing all {len(company_list)} companies automatically")
    else:
        proceed = input(f"Analyze all {len(company_list)} companies in PARALLEL and generate sector report? (y/n): ").strip().lower()
    
    if proceed != 'y':
        print("\n👋 Analysis cancelled")
        return
    
    # PARALLEL ANALYSIS
    print("\n" + "="*70)
    print("🚀 STARTING PARALLEL COMPREHENSIVE ANALYSIS")
    print("="*70)
    print(f"\n⚡ Running {len(company_list)} companies simultaneously")
    print(f"⏱️  Estimated time: 3-5 minutes (vs {len(company_list) * 3}-{len(company_list) * 5} minutes sequential)\n")
    
    print("🔄 Starting parallel analysis...")
    
    # Run all company analyses in parallel
    tasks = [analyze_company_comprehensive(company) for company in company_list]
    company_analyses = await asyncio.gather(*tasks)
    
    print(f"\n✅ All {len(company_list)} companies analyzed in parallel!")
    
    # Generate sector report
    print("\n" + "="*70)
    print("📊 SYNTHESIZING SECTOR REPORT")
    print("="*70)
    
    sector_report = await generate_sector_report(company_analyses)
    
    # Save report
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_file = f"SECTOR_REPORT_Financial_Services_{timestamp}.md"
    
    with open(report_file, 'w', encoding='utf-8') as f:
        f.write(f"# FINANCIAL SERVICES SECTOR RESEARCH REPORT\n")
        f.write(f"**Generated**: {datetime.now().strftime('%B %d, %Y at %I:%M %p')}\n")
        f.write(f"**Analyst**: AI Research Team\n")
        f.write(f"**Coverage**: {', '.join(company_list)}\n")
        f.write(f"**Sector**: Financial Services / NBFCs (India)\n")
        f.write(f"**Processing**: Parallel Analysis ({len(company_list)} companies)\n\n")
        f.write("---\n\n")
        f.write(sector_report)
        f.write("\n\n---\n\n")
        f.write("## APPENDIX: INDIVIDUAL COMPANY ANALYSES\n\n")
        
        for analysis in company_analyses:
            f.write(f"\n### {analysis['company']}\n\n")
            f.write(f"#### Sector Metrics\n{analysis['sector_metrics']}\n\n")
            f.write(f"#### Growth & Profitability\n{analysis['growth_profitability']}\n\n")
            f.write(f"#### General Analysis\n{analysis['general_analysis']}\n\n")
            f.write("---\n\n")
    
    # Final summary
    print("\n" + "="*70)
    print("🎉 PARALLEL SECTOR ANALYSIS COMPLETE!")
    print("="*70)
    print(f"\n📊 Companies Analyzed: {len(company_list)}")
    print(f"⚡ Processing Mode: Parallel (simultaneous)")
    print(f"📄 Report Saved: {report_file}")
    print(f"📏 Report Size: {len(sector_report):,} characters")
    print(f"⏱️  Time Saved: ~{len(company_list) * 2}-{len(company_list) * 4} minutes")
    print("\n" + "="*70)
    print("\n✨ Your comprehensive sector research report is ready!\n")

if __name__ == "__main__":
    asyncio.run(main())
