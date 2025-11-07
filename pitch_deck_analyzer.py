"""
Pitch Deck Analyzer - Parallel Analysis Against Investment Thesis

This system:
1. Fetches investment thesis from Notion page
2. Loads multiple pitch decks from a folder into knowledge base
3. Analyzes each pitch deck in parallel against the thesis
4. Scores and ranks startups based on alignment
5. Generates comprehensive comparative report
6. Saves results to Notion
"""

import os
import asyncio
from pathlib import Path
from dotenv import load_dotenv
from typing import List, Dict
import requests
from datetime import datetime

from agno.agent import Agent
from agno.team import Team
from agno.workflow import Workflow, Step, StepInput, StepOutput
from agno.models.openai import OpenAIChat
from agno.models.openrouter import OpenRouter
from agno.knowledge import Knowledge
from agno.knowledge.embedder.openai import OpenAIEmbedder
from agno.knowledge.reader.pdf_reader import PDFReader
from agno.vectordb.lancedb import LanceDb, SearchType
from agno.tools.notion import NotionTools
from agno.db.sqlite import SqliteDb

load_dotenv()

# =====================================================
# CONFIGURATION
# =====================================================

# Notion configuration
INVESTMENT_THESIS_PAGE_ID = os.getenv("INVESTMENT_THESIS_PAGE_ID", "")
RESULTS_PAGE_ID = os.getenv("PITCH_RESULTS_PAGE_ID", "")
NOTION_TOKEN = os.getenv("NOTION_API_KEY")

# Directories
PITCH_DECKS_DIR = Path("pitch_decks")
PITCH_DECKS_DIR.mkdir(parents=True, exist_ok=True)

# =====================================================
# STEP 1: FETCH INVESTMENT THESIS FROM NOTION
# =====================================================

def fetch_investment_thesis(page_id: str) -> str:
    """
    Fetch investment thesis from Notion page.
    
    Returns the full content including:
    - Investment focus areas
    - Target sectors/industries
    - Stage preferences (seed, series A, etc.)
    - Geographic focus
    - Key metrics and criteria
    - Deal breakers
    """
    
    if not NOTION_TOKEN:
        return "No investment thesis available - NOTION_API_KEY not set"
    
    headers = {
        "Authorization": f"Bearer {NOTION_TOKEN}",
        "Notion-Version": "2022-06-28"
    }
    
    # Get page properties
    page_url = f"https://api.notion.com/v1/pages/{page_id}"
    page_response = requests.get(page_url, headers=headers)
    
    if page_response.status_code != 200:
        return f"Error fetching Notion page: {page_response.text}"
    
    thesis_content = ""
    
    # Get page title
    page_data = page_response.json()
    for prop_name, prop_data in page_data.get("properties", {}).items():
        if prop_data["type"] == "title":
            for text_item in prop_data["title"]:
                thesis_content += "# " + text_item.get("plain_text", "") + "\n\n"
    
    # Fetch page blocks (content)
    blocks_url = f"https://api.notion.com/v1/blocks/{page_id}/children"
    blocks_response = requests.get(blocks_url, headers=headers)
    
    if blocks_response.status_code != 200:
        return thesis_content or "Error fetching content"
    
    blocks_data = blocks_response.json()
    
    # Parse blocks
    for block in blocks_data.get("results", []):
        block_type = block.get("type")
        
        if block_type == "paragraph":
            for text_item in block.get("paragraph", {}).get("rich_text", []):
                thesis_content += text_item.get("plain_text", "")
            thesis_content += "\n\n"
        
        elif block_type == "heading_1":
            for text_item in block.get("heading_1", {}).get("rich_text", []):
                thesis_content += "# " + text_item.get("plain_text", "") + "\n\n"
        
        elif block_type == "heading_2":
            for text_item in block.get("heading_2", {}).get("rich_text", []):
                thesis_content += "## " + text_item.get("plain_text", "") + "\n\n"
        
        elif block_type == "heading_3":
            for text_item in block.get("heading_3", {}).get("rich_text", []):
                thesis_content += "### " + text_item.get("plain_text", "") + "\n\n"
        
        elif block_type == "bulleted_list_item":
            for text_item in block.get("bulleted_list_item", {}).get("rich_text", []):
                thesis_content += "- " + text_item.get("plain_text", "") + "\n"
        
        elif block_type == "numbered_list_item":
            for text_item in block.get("numbered_list_item", {}).get("rich_text", []):
                thesis_content += "1. " + text_item.get("plain_text", "") + "\n"
    
    return thesis_content.strip()

# =====================================================
# STEP 2: SETUP KNOWLEDGE BASE FOR PITCH DECKS
# =====================================================

pitch_decks_kb = Knowledge(
    vector_db=LanceDb(
        table_name="pitch_decks",
        uri="tmp/lancedb/pitch_decks",
        search_type=SearchType.hybrid,
        embedder=OpenAIEmbedder(id="text-embedding-3-small", dimensions=1536),
    ),
)

# =====================================================
# STEP 3: CREATE SPECIALIZED AGENTS
# =====================================================

# Agent 1: Pitch Deck Analyst - Extracts key information from pitch decks
pitch_analyst = Agent(
    name="Pitch Deck Analyst",
    role="Extract and analyze key information from startup pitch decks",
    model=OpenAIChat(id="gpt-4o"),
    knowledge=pitch_decks_kb,
    search_knowledge=True,
    instructions=[
        "You are an expert at analyzing startup pitch decks and extracting key information.",
        "",
        "Extract and analyze the following from each pitch deck:",
        "",
        "1. COMPANY BASICS:",
        "   - Company name and tagline",
        "   - Problem being solved",
        "   - Solution/product description",
        "   - Unique value proposition",
        "",
        "2. MARKET ANALYSIS:",
        "   - Target market and size (TAM, SAM, SOM)",
        "   - Market trends and opportunity",
        "   - Target customer segments",
        "",
        "3. BUSINESS MODEL:",
        "   - Revenue model and pricing",
        "   - Customer acquisition strategy",
        "   - Unit economics",
        "   - Go-to-market strategy",
        "",
        "4. TRACTION & METRICS:",
        "   - Current metrics (revenue, users, growth rate)",
        "   - Key milestones achieved",
        "   - Customer testimonials or case studies",
        "",
        "5. COMPETITIVE LANDSCAPE:",
        "   - Direct and indirect competitors",
        "   - Competitive advantages",
        "   - Barriers to entry",
        "",
        "6. TEAM:",
        "   - Founders and key team members",
        "   - Relevant experience and expertise",
        "   - Advisory board",
        "",
        "7. FINANCIALS:",
        "   - Financial projections",
        "   - Funding history",
        "   - Current runway",
        "   - Use of funds",
        "",
        "8. ASK:",
        "   - Funding amount requested",
        "   - Valuation (if mentioned)",
        "   - Timeline and milestones",
        "",
        "Search your knowledge base thoroughly and provide detailed extraction.",
    ],
    markdown=True,
)

# Agent 2: Investment Thesis Matcher - Scores alignment with thesis
thesis_matcher = Agent(
    name="Investment Thesis Matcher",
    role="Evaluate pitch decks against investment thesis and score alignment",
    model=OpenAIChat(id="gpt-4o"),
    instructions=[
        "You are an expert VC analyst who evaluates startups against investment criteria.",
        "",
        "Given a pitch deck analysis and an investment thesis, score the startup on these dimensions:",
        "",
        "1. STRATEGIC FIT (0-10):",
        "   - Alignment with focus sectors/industries",
        "   - Fit with investment themes",
        "   - Geographic alignment",
        "",
        "2. STAGE ALIGNMENT (0-10):",
        "   - Match with preferred funding stage",
        "   - Traction appropriate for stage",
        "   - Readiness for investment",
        "",
        "3. MARKET OPPORTUNITY (0-10):",
        "   - Market size and growth potential",
        "   - Problem significance",
        "   - Timing and market readiness",
        "",
        "4. COMPETITIVE POSITION (0-10):",
        "   - Unique differentiation",
        "   - Defensibility and moat",
        "   - Competitive advantages",
        "",
        "5. TEAM QUALITY (0-10):",
        "   - Founder experience and track record",
        "   - Team completeness",
        "   - Domain expertise",
        "",
        "6. BUSINESS MODEL (0-10):",
        "   - Revenue model clarity",
        "   - Unit economics",
        "   - Scalability potential",
        "",
        "7. TRACTION (0-10):",
        "   - Current metrics and growth",
        "   - Product-market fit signals",
        "   - Momentum indicators",
        "",
        "8. FINANCIAL VIABILITY (0-10):",
        "   - Reasonable projections",
        "   - Capital efficiency",
        "   - Path to profitability",
        "",
        "9. DEAL TERMS (0-10):",
        "   - Valuation reasonableness",
        "   - Investment amount fit",
        "   - Terms alignment",
        "",
        "10. RISKS & RED FLAGS (0-10):",
        "    - Identify deal breakers",
        "    - Assess major risks",
        "    - Regulatory/legal concerns",
        "",
        "Provide:",
        "- Individual scores (0-10) for each dimension",
        "- Total score (0-100)",
        "- Overall recommendation (Strong Pass, Pass, Maybe, No)",
        "- Key strengths (top 3)",
        "- Key concerns (top 3)",
        "- Investment recommendation summary",
    ],
    markdown=True,
)

# Agent 3: Comparative Analyst - Ranks and compares all startups
comparative_analyst = Agent(
    name="Comparative Analyst",
    role="Compare multiple startups and provide investment recommendations",
    model=OpenRouter(id="openai/gpt-4o"),
    instructions=[
        "You are a senior VC partner who reviews multiple investment opportunities and makes recommendations.",
        "",
        "Given analyses of multiple startups:",
        "",
        "1. RANKING:",
        "   - Rank startups by total score",
        "   - Identify top 3 investment opportunities",
        "   - Categorize into: Strong Pass, Pass, Maybe, No",
        "",
        "2. COMPARATIVE ANALYSIS:",
        "   - Compare strengths and weaknesses",
        "   - Identify unique differentiators",
        "   - Highlight standout features",
        "",
        "3. PORTFOLIO FIT:",
        "   - Assess strategic fit with portfolio",
        "   - Identify complementary opportunities",
        "   - Flag potential conflicts",
        "",
        "4. RECOMMENDATIONS:",
        "   - Priority order for follow-up",
        "   - Suggested next steps for each",
        "   - Due diligence focus areas",
        "",
        "5. EXECUTIVE SUMMARY:",
        "   - Key takeaways",
        "   - Investment thesis validation",
        "   - Action items",
        "",
        "Present findings in a clear, actionable format for investment committee review.",
    ],
    markdown=True,
)

# Agent 4: Notion Report Writer - Formats and saves to Notion
notion_writer = Agent(
    name="Notion Report Writer",
    role="Create structured investment analysis reports in Notion",
    model=OpenRouter(id="openai/gpt-4o"),
    tools=[NotionTools(database_id=RESULTS_PAGE_ID)] if NOTION_TOKEN and RESULTS_PAGE_ID else [],
    instructions=[
        "You create well-structured investment analysis reports for Notion.",
        "",
        "Format the report with:",
        "- Executive Summary at the top",
        "- Ranked list of startups with scores",
        "- Individual startup deep dives",
        "- Comparative analysis section",
        "- Recommendations and next steps",
        "",
        "Use clear headings, tables for scores, and bullet points for key insights.",
        "Make it easy for partners to review and make decisions.",
    ],
    markdown=True,
)

# =====================================================
# STEP 4: HELPER FUNCTIONS
# =====================================================

async def add_pitch_deck(file_path: str, company_name: str = None):
    """Add a pitch deck to the knowledge base"""
    pdf_reader = PDFReader(chunk_size=2000, chunk_overlap=300)
    
    if not company_name:
        company_name = Path(file_path).stem
    
    await pitch_decks_kb.add_content_async(
        path=file_path,
        reader=pdf_reader,
        metadata={
            "source": "pitch_deck",
            "company_name": company_name,
            "date_added": datetime.now().isoformat(),
            "file_path": file_path,
        }
    )
    print(f"✅ Added pitch deck: {company_name}")

async def load_all_pitch_decks():
    """Load all pitch decks from the pitch_decks folder"""
    pitch_files = list(PITCH_DECKS_DIR.glob("*.pdf"))
    
    if not pitch_files:
        print(f"⚠️  No pitch decks found in {PITCH_DECKS_DIR}")
        return []
    
    print(f"\n📊 Loading {len(pitch_files)} pitch decks...")
    print("-" * 60)
    
    companies = []
    for pdf_file in pitch_files:
        company_name = pdf_file.stem
        companies.append(company_name)
        await add_pitch_deck(str(pdf_file), company_name)
    
    return companies

async def analyze_single_pitch(company_name: str, investment_thesis: str) -> Dict:
    """Analyze a single pitch deck against the investment thesis"""
    
    print(f"\n🔍 Analyzing: {company_name}")
    
    # Step 1: Extract pitch deck information
    extraction_prompt = f"""
    Analyze the pitch deck for {company_name} in your knowledge base.
    
    Extract all key information following the 8-section format:
    1. Company Basics
    2. Market Analysis
    3. Business Model
    4. Traction & Metrics
    5. Competitive Landscape
    6. Team
    7. Financials
    8. Ask
    
    Search thoroughly and provide detailed extraction.
    """
    
    pitch_info = await pitch_analyst.arun(extraction_prompt)
    
    # Step 2: Score against investment thesis
    scoring_prompt = f"""
    Investment Thesis:
    {investment_thesis}
    
    ---
    
    Pitch Deck Analysis:
    {pitch_info.content}
    
    ---
    
    Score this startup against the investment thesis on all 10 dimensions (0-10 each).
    Provide total score, recommendation, strengths, concerns, and summary.
    """
    
    scoring_result = await thesis_matcher.arun(scoring_prompt)
    
    return {
        "company_name": company_name,
        "pitch_analysis": pitch_info.content,
        "scoring": scoring_result.content,
    }

# =====================================================
# STEP 5: MAIN ANALYSIS WORKFLOW
# =====================================================

async def analyze_all_pitches(investment_thesis: str, companies: List[str]):
    """Analyze all pitch decks in parallel"""
    
    print("\n" + "="*60)
    print("🚀 Starting Parallel Analysis")
    print("="*60)
    
    # Analyze all pitches in parallel
    tasks = [analyze_single_pitch(company, investment_thesis) for company in companies]
    results = await asyncio.gather(*tasks)
    
    print("\n" + "="*60)
    print("✅ All Analyses Complete")
    print("="*60)
    
    return results

async def generate_comparative_report(results: List[Dict], investment_thesis: str):
    """Generate comparative analysis report"""
    
    print("\n📊 Generating Comparative Report...")
    
    # Combine all results
    combined_analysis = "\n\n".join([
        f"## {r['company_name']}\n\n{r['scoring']}"
        for r in results
    ])
    
    comparative_prompt = f"""
    Investment Thesis:
    {investment_thesis}
    
    ---
    
    Individual Startup Analyses:
    {combined_analysis}
    
    ---
    
    Provide comprehensive comparative analysis:
    1. Rank all startups by score
    2. Categorize into Strong Pass/Pass/Maybe/No
    3. Compare and contrast
    4. Portfolio fit assessment
    5. Recommendations and next steps
    6. Executive summary
    """
    
    comparative_report = await comparative_analyst.arun(comparative_prompt)
    
    return comparative_report.content

async def save_to_notion(full_report: str):
    """Save the analysis report to Notion with proper chunking"""
    
    if not NOTION_TOKEN or not RESULTS_PAGE_ID:
        print("\n⚠️  Notion save skipped - credentials not configured")
        return
    
    print("\n📝 Saving report to Notion...")
    
    # Direct API approach to handle Notion's 2000 char limit per block
    headers = {
        "Authorization": f"Bearer {NOTION_TOKEN}",
        "Content-Type": "application/json",
        "Notion-Version": "2022-06-28"
    }
    
    # Split report into sections
    sections = full_report.split('\n## ')
    
    # Prepare blocks
    blocks = []
    
    # Add title
    if sections:
        title = sections[0].replace('# ', '').strip()
        first_lines = title.split('\n', 1)
        blocks.append({
            "object": "block",
            "type": "heading_1",
            "heading_1": {
                "rich_text": [{"type": "text", "text": {"content": first_lines[0][:2000]}}]
            }
        })
    
    # Process each section
    for i, section in enumerate(sections[1:] if len(sections) > 1 else []):
        lines = section.split('\n')
        section_title = lines[0].strip()
        section_content = '\n'.join(lines[1:]).strip()
        
        # Add section heading
        blocks.append({
            "object": "block",
            "type": "heading_2",
            "heading_2": {
                "rich_text": [{"type": "text", "text": {"content": section_title[:2000]}}]
            }
        })
        
        # Chunk content into 1800 char pieces (leaving buffer)
        chunk_size = 1800
        content_chunks = [section_content[i:i+chunk_size] for i in range(0, len(section_content), chunk_size)]
        
        for chunk in content_chunks[:10]:  # Limit to 10 chunks per section
            if chunk.strip():
                blocks.append({
                    "object": "block",
                    "type": "paragraph",
                    "paragraph": {
                        "rich_text": [{"type": "text", "text": {"content": chunk}}]
                    }
                })
    
    # Add blocks to Notion page in batches (max 100 per request)
    url = f"https://api.notion.com/v1/blocks/{RESULTS_PAGE_ID}/children"
    
    batch_size = 100
    for i in range(0, len(blocks), batch_size):
        batch = blocks[i:i+batch_size]
        
        try:
            response = requests.patch(url, headers=headers, json={"children": batch})
            
            if response.status_code == 200:
                print(f"✅ Added {len(batch)} blocks to Notion")
            else:
                print(f"⚠️  Notion API error: {response.status_code}")
                print(f"   Response: {response.text[:500]}")
        except Exception as e:
            print(f"⚠️  Error saving batch to Notion: {e}")
    
    print(f"✅ Report saved to Notion: {RESULTS_PAGE_ID}")

# =====================================================
# STEP 6: MAIN EXECUTION
# =====================================================

async def main():
    """Main execution flow"""
    
    print("\n" + "="*60)
    print("🎯 Pitch Deck Analyzer - Investment Thesis Alignment")
    print("="*60 + "\n")
    
    # Step 1: Fetch investment thesis
    print("📋 Fetching Investment Thesis from Notion...")
    print("-" * 60)
    
    if not INVESTMENT_THESIS_PAGE_ID:
        thesis_id = input("Enter Notion Investment Thesis Page ID: ").strip()
        if not thesis_id:
            print("❌ No investment thesis page ID provided")
            return
    else:
        thesis_id = INVESTMENT_THESIS_PAGE_ID
    
    investment_thesis = fetch_investment_thesis(thesis_id)
    
    if "Error" in investment_thesis:
        print(f"❌ {investment_thesis}")
        return
    
    print(f"✅ Investment thesis loaded ({len(investment_thesis)} characters)")
    print(f"\nThesis Preview:\n{investment_thesis[:300]}...\n")
    
    # Step 2: Load pitch decks
    companies = await load_all_pitch_decks()
    
    if not companies:
        print("\n❌ No pitch decks to analyze")
        print(f"   Add PDF pitch decks to: {PITCH_DECKS_DIR}")
        return
    
    print(f"\n✅ Loaded {len(companies)} pitch decks")
    print("   Companies:", ", ".join(companies))
    
    # Step 3: Confirm analysis
    print("\n" + "-" * 60)
    proceed = input(f"Analyze {len(companies)} pitch decks against thesis? (y/n): ").strip().lower()
    
    if proceed != 'y':
        print("👋 Analysis cancelled")
        return
    
    # Step 4: Run parallel analysis
    results = await analyze_all_pitches(investment_thesis, companies)
    
    # Step 5: Generate comparative report
    comparative_report = await generate_comparative_report(results, investment_thesis)
    
    # Step 6: Compile full report
    full_report = f"""
# Investment Analysis Report
Generated: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

## Investment Thesis
{investment_thesis}

---

## Comparative Analysis
{comparative_report}

---

## Individual Analyses

"""
    
    for result in results:
        full_report += f"""
### {result['company_name']}

#### Pitch Deck Analysis
{result['pitch_analysis']}

#### Scoring & Evaluation
{result['scoring']}

---

"""
    
    # Step 7: Save results
    print("\n" + "="*60)
    print("💾 Saving Results")
    print("="*60)
    
    # Save to file
    output_file = f"investment_analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(full_report)
    print(f"✅ Report saved to: {output_file}")
    
    # Save to Notion
    await save_to_notion(full_report)
    
    # Final summary
    print("\n" + "="*60)
    print("🎉 Analysis Complete!")
    print("="*60)
    print(f"📊 Analyzed: {len(companies)} startups")
    print(f"📄 Report: {output_file}")
    if RESULTS_PAGE_ID:
        print(f"📝 Notion: https://notion.so/{RESULTS_PAGE_ID}")
    print("="*60 + "\n")

if __name__ == "__main__":
    """
    Setup Instructions:
    
    1. Set environment variables in .env:
       OPENAI_API_KEY=your_key
       OPENROUTER_API_KEY=your_key
       NOTION_API_KEY=your_key
       INVESTMENT_THESIS_PAGE_ID=your_notion_page_id
       PITCH_RESULTS_PAGE_ID=your_results_page_id
    
    2. Add pitch decks to pitch_decks/ folder:
       - Save as PDF files
       - Name them with company names (e.g., "Startup_A.pdf")
    
    3. Run the script:
       python pitch_deck_analyzer.py
    """
    
    asyncio.run(main())
