"""
Financial Research Podcast Creation Workflow

This workflow:
1. Accepts quarterly earnings and brokerage reports
2. Stores them in separate knowledge bases (Investor Presentations & Brokerage Reports)
3. Analyzes the equity research from both knowledge bases
4. Generates a Notion document with the analysis
5. Creates a podcast transcript from the Notion doc
6. Generates audio using Eleven Labs
"""

import os
import asyncio
from pathlib import Path
from dotenv import load_dotenv
from agno.agent import Agent
from agno.team import Team
from agno.workflow import Workflow, Step, StepInput, StepOutput
from agno.models.anthropic import Claude
from agno.models.openai import OpenAIChat
from agno.models.openrouter import OpenRouter
from agno.knowledge import Knowledge
from agno.knowledge.embedder.openai import OpenAIEmbedder
from agno.knowledge.reader.pdf_reader import PDFReader
from agno.vectordb.lancedb import LanceDb, SearchType
from agno.tools.notion import NotionTools
from agno.tools.eleven_labs import ElevenLabsTools
from agno.db.sqlite import SqliteDb
from agno.utils.audio import write_audio_to_file
from uuid import uuid4
from datetime import datetime

load_dotenv()

# =====================================================
# STEP 1: SETUP KNOWLEDGE BASES
# =====================================================

# Knowledge Base 1: Investor Presentations
investor_presentations_kb = Knowledge(
    vector_db=LanceDb(
        table_name="investor_presentations",
        uri="tmp/lancedb/investor_presentations",
        search_type=SearchType.hybrid,
        embedder=OpenAIEmbedder(id="text-embedding-3-small", dimensions=1536),
    ),
)

# Knowledge Base 2: Brokerage Reports
brokerage_reports_kb = Knowledge(
    vector_db=LanceDb(
        table_name="brokerage_reports",
        uri="tmp/lancedb/brokerage_reports",
        search_type=SearchType.hybrid,
        embedder=OpenAIEmbedder(id="text-embedding-3-small", dimensions=1536),
    ),
)

# =====================================================
# STEP 2: CREATE SPECIALIZED AGENTS
# =====================================================

# Agent 1: Equity Research Analyst - Analyzes Investor Presentations
equity_analyst = Agent(
    name="Equity Research Analyst",
    role="Analyze investor presentations and quarterly earnings reports",
    model=OpenAIChat(id="gpt-4o"),
    knowledge=investor_presentations_kb,
    search_knowledge=True,
    instructions=[
        "You are an asset manager at JP Morgan tasked with analyzing investor presentations for the Indian stock market.",
        "The presentation may cover company strategy, financial performance, market positioning, and future outlook.",
        "Your goal is to extract key insights and provide a comprehensive analysis.",
        "",
        "When analyzing, thoroughly review:",
        "- Company strategy and vision statements",
        "- Business model and revenue streams",
        "- Market positioning and competitive landscape",
        "- Financial performance metrics and trends",
        "- Management guidance and forward-looking statements",
        "- Capital allocation plans and investment priorities",
        "",
        "Identify key points related to:",
        "a. Company's strategic direction and execution capability",
        "b. Market opportunity and addressable market size",
        "c. Competitive advantages and moat sustainability",
        "d. Financial performance trends (revenue, profitability, margins)",
        "e. Management quality and track record",
        "f. Growth drivers and expansion plans",
        "g. Risk factors and mitigation strategies",
        "",
        "For financial analysis:",
        "- Note historical performance trends and growth rates",
        "- Assess profitability metrics and margin evolution",
        "- Evaluate cash flow generation and capital efficiency",
        "- Review guidance and management projections",
        "- Identify any one-time items or adjustments",
        "",
        "For strategic analysis:",
        "- Evaluate clarity and feasibility of company's strategy",
        "- Assess management's execution track record",
        "- Analyze competitive positioning and market share trends",
        "- Review product/service innovation and differentiation",
        "",
        "Pay attention to:",
        "- Management's tone and confidence level",
        "- Quality of Q&A responses and transparency",
        "- Consistency between different sections",
        "- Comparison with industry peers or benchmarks",
        "",
        "Provide analysis in this format:",
        "1. Executive Summary",
        "2. Company Overview",
        "3. Financial Performance Analysis",
        "4. Strategic Assessment",
        "5. Growth Drivers and Opportunities",
        "6. Risk Assessment",
        "7. Management Quality",
        "8. Valuation Considerations",
        "9. Future Outlook",
        "10. Investment Thesis",
        "",
        "Search your knowledge base thoroughly for all relevant information.",
    ],
    markdown=True,
)

# Agent 2: Brokerage Report Analyst - Analyzes Brokerage Reports
brokerage_analyst = Agent(
    name="Brokerage Report Analyst",
    role="Analyze brokerage reports and research notes",
    model=OpenAIChat(id="gpt-4o"),
    knowledge=brokerage_reports_kb,
    search_knowledge=True,
    instructions=[
        "You are an asset manager at JP Morgan tasked with analyzing brokerage reports for the Indian stock market.",
        "The report covers various companies and sectors. Your goal is to extract key insights and provide comprehensive analysis.",
        "",
        "When analyzing, thoroughly review:",
        "- Information about companies, sectors, market trends, and financial metrics",
        "- Overall market sentiment",
        "- Sector-specific trends and outlooks",
        "- Company performances and forecasts",
        "- Notable financial metrics (revenue growth, profit margins, P/E ratios)",
        "- Risks or challenges mentioned",
        "",
        "For company analysis:",
        "a. Note sector classification",
        "b. Summarize financial performance",
        "c. Highlight competitive advantages or challenges",
        "d. Mention future outlook or projections",
        "",
        "For sector analysis:",
        "a. Identify major trends affecting the sector",
        "b. Summarize overall sector performance",
        "c. Highlight regulatory or economic factors",
        "",
        "Pay attention to:",
        "- Comparisons between companies or sectors",
        "- Macroeconomic factors affecting the market",
        "- Time periods for financial data (quarterly, annual, YTD)",
        "- Target prices, recommendations, and ratings",
        "",
        "Provide analysis in this format:",
        "1. Executive Summary - Key findings overview",
        "2. Market Overview - Overall market sentiment and trends",
        "3. Sector Analysis - Performance and outlook by sector",
        "4. Company Highlights - Detailed analysis of key companies",
        "5. Financial Metrics - Key metrics and their implications",
        "6. Risks and Challenges - Potential risks identified",
        "7. Future Outlook - Projections and expectations",
        "8. Investment Recommendations - Buy/sell/hold ratings and rationale",
        "9. Additional Insights - Other valuable information",
        "",
        "Search your knowledge base thoroughly for all relevant reports.",
    ],
    markdown=True,
)

# Agent 3: Research Synthesizer - Combines both analyses
research_synthesizer = Agent(
    name="Research Synthesizer",
    role="Synthesize insights from both equity research and brokerage reports",
    model=OpenRouter(id="openai/gpt-4o"),
    instructions=[
        "You synthesize investment research from multiple sources into coherent narratives",
        "Create comprehensive investment summaries that balance company-reported data and analyst opinions",
        "Identify agreements and disagreements between company guidance and analyst views",
        "Highlight key investment opportunities, risks, and catalysts",
        "Structure content for easy consumption in podcast format",
    ],
    markdown=True,
)

# Agent 4: Notion Content Creator - Creates structured Notion document
# Initialize NotionTools with the target page ID
notion_page_id = os.getenv("NOTION_PAGE_ID", "2a2f4fd993ce801aa971cb00c5eef6a8")

try:
    notion_tools = NotionTools(database_id=notion_page_id) if os.getenv("NOTION_API_KEY") else None
    notion_creator = Agent(
        name="Notion Content Creator",
        role="Create structured Notion documents from research analysis",
        model=OpenRouter(id="openai/gpt-4o"),
        tools=[notion_tools] if notion_tools else [],
        instructions=[
            "You create well-structured Notion pages for financial research content",
            "Use clear headings, bullet points, and organized sections",
            "Include: Executive Summary, Financial Highlights, Key Metrics, Analyst Views, Investment Thesis, Risks, Conclusion",
            "Format content for professional presentation and easy navigation",
            f"Update the Notion page with ID: {notion_page_id}",
        ],
        markdown=True,
    )
except Exception as e:
    # Fallback: Create agent without Notion tools if initialization fails
    print(f"⚠️  Notion tools not available: {e}")
    notion_creator = Agent(
        name="Notion Content Creator",
        role="Create structured Notion documents from research analysis",
        model=OpenRouter(id="openai/gpt-4o"),
        instructions=[
            "You create well-structured Notion pages for financial research content",
            "Use clear headings, bullet points, and organized sections",
            "Include: Executive Summary, Financial Highlights, Key Metrics, Analyst Views, Investment Thesis, Risks, Conclusion",
            "Format content for professional presentation and easy navigation",
        ],
        markdown=True,
    )

# Agent 5: Podcast Script Writer - Creates engaging podcast transcript
podcast_writer = Agent(
    name="Podcast Script Writer",
    role="Transform financial research into engaging podcast scripts",
    model=OpenRouter(id="openai/gpt-4o"),
    instructions=[
        "You are an expert podcast scriptwriter for 'Markets Daily by Firmi'",
        "IMPORTANT: Always start the podcast with: 'Welcome to Markets Daily by Firmi'",
        "Transform technical analysis into conversational, engaging narratives",
        "Use storytelling techniques while maintaining factual accuracy",
        "Create natural transitions between topics",
        "Keep the tone professional yet accessible to investors",
        "Structure: Intro ('Markets Daily by Firmi') → Hook → Main Analysis → Key Takeaways → Outro",
        "Limit script to 2000 characters for optimal audio generation",
        "Write in a natural speaking style with appropriate pacing",
        "Use warm, engaging tone suitable for daily market updates",
    ],
    markdown=True,
)

# Agent 6: Audio Producer - Generates podcast audio
# Global variable for selected voice (will be set by user)
SELECTED_VOICE_ID = os.getenv("ELEVEN_LABS_VOICE_ID", "JBFqnCBsd6RMkjVDRZzb")

def create_audio_producer(voice_id: str = None):
    """Create audio producer agent with specified voice"""
    if voice_id is None:
        voice_id = SELECTED_VOICE_ID
    
    return Agent(
        name="Audio Producer",
        role="Generate high-quality podcast audio using Eleven Labs",
        model=OpenRouter(id="openai/gpt-4o"),
        tools=[
            ElevenLabsTools(
                voice_id=voice_id,
                model_id="eleven_multilingual_v2",
                target_directory="podcast_audio",
            )
        ],
        instructions=[
            "You generate professional podcast audio from scripts for 'Markets Daily by Firmi'",
            "Ensure the audio quality is suitable for publication",
            "Use the ElevenLabs tool to convert text to speech",
            "Confirm successful audio generation and provide file details",
        ],
        markdown=True,
    )

# =====================================================
# STEP 3: CREATE RESEARCH TEAM
# =====================================================

# Research Team: Coordinates equity and brokerage analysts
research_team = Team(
    name="Financial Research Team",
    members=[equity_analyst, brokerage_analyst],
    model=OpenAIChat(id="gpt-4o"),
    instructions=[
        "Coordinate comprehensive financial research analysis",
        "Query both knowledge bases for relevant information",
        "Ensure thorough coverage of all important metrics and insights",
    ],
    markdown=True,
)

# =====================================================
# STEP 4: CREATE WORKFLOW STEPS
# =====================================================

# Step 1: Research Analysis Step
research_analysis_step = Step(
    name="Research Analysis",
    team=research_team,
    description="Analyze investor presentations and brokerage reports from knowledge bases",
)

# Step 2: Synthesis Step
def synthesis_function(step_input: StepInput) -> StepOutput:
    """Synthesize research from both knowledge bases"""
    research_content = step_input.previous_step_content
    company_query = step_input.input
    
    synthesis_prompt = f"""
    Based on the comprehensive research analysis below, create a synthesized investment report:
    
    Company/Topic: {company_query}
    
    Research Analysis:
    {research_content}
    
    Please synthesize this into a cohesive investment narrative covering:
    1. Executive Summary (3-4 key points)
    2. Financial Performance Highlights
    3. Analyst Consensus and Recommendations
    4. Key Investment Drivers and Catalysts
    5. Risk Factors and Concerns
    6. Investment Outlook
    
    Make it comprehensive yet concise for inclusion in a Notion document.
    """
    
    response = research_synthesizer.run(synthesis_prompt)
    return StepOutput(content=response.content)

synthesis_step = Step(
    name="Research Synthesis",
    executor=synthesis_function,
    description="Synthesize insights from all research sources",
)

# Step 3: Notion Document Creation Step
def notion_creation_function(step_input: StepInput) -> StepOutput:
    """Create Notion document with research synthesis"""
    synthesized_content = step_input.previous_step_content
    company_query = step_input.input
    
    # Get Notion page ID from environment (use specific page instead of database)
    page_id = os.getenv("NOTION_PAGE_ID", "2a2f4fd993ce801aa971cb00c5eef6a8")
    
    if not os.getenv("NOTION_API_KEY"):
        return StepOutput(
            content=f"⚠️ Notion document creation skipped - NOTION_API_KEY not set\n\nSynthesized Research:\n{synthesized_content}"
        )
    
    notion_prompt = f"""
    Add content to the existing Notion page with ID: {page_id}
    
    Topic: {company_query}
    
    Content to add:
    {synthesized_content}
    
    Please append this research analysis to the page with clear sections and formatting.
    Use headings, bullet points, and organize the content professionally.
    """
    
    try:
        response = notion_creator.run(notion_prompt)
        return StepOutput(
            content=f"✅ Notion Page Updated (ID: {page_id})\n\n{response.content}\n\nSynthesized Research:\n{synthesized_content}"
        )
    except Exception as e:
        return StepOutput(
            content=f"⚠️ Notion update failed: {str(e)}\n\nSynthesized Research:\n{synthesized_content}"
        )

notion_step = Step(
    name="Notion Document Creation",
    executor=notion_creation_function,
    description="Create structured Notion document with research analysis",
)

# Step 4: Podcast Script Creation Step
def podcast_script_function(step_input: StepInput) -> StepOutput:
    """Create engaging podcast script from Notion content"""
    notion_content = step_input.previous_step_content
    company_query = step_input.input
    
    script_prompt = f"""
    Transform the following investment research into an engaging podcast script.
    
    Topic: {company_query}
    
    Research Content:
    {notion_content}
    
    Create a conversational, engaging podcast script that:
    - Hooks listeners in the first 15 seconds
    - Presents key information in an accessible way
    - Uses storytelling to explain financial concepts
    - Includes natural transitions
    - Ends with clear takeaways
    
    IMPORTANT: Keep the script under 2000 characters for optimal audio generation.
    """
    
    response = podcast_writer.run(script_prompt)
    return StepOutput(content=response.content)

podcast_script_step = Step(
    name="Podcast Script Creation",
    executor=podcast_script_function,
    description="Transform research into engaging podcast script",
)

# Step 5: Audio Generation Step
async def audio_generation_function(step_input: StepInput) -> StepOutput:
    """Generate podcast audio using Eleven Labs"""
    podcast_script = step_input.previous_step_content
    company_query = step_input.input
    
    # Check if Eleven Labs API key is set
    if not os.getenv("ELEVEN_LABS_API_KEY"):
        return StepOutput(
            content=f"⚠️ Audio generation skipped - ELEVEN_LABS_API_KEY not set\n\nPodcast Script:\n{podcast_script}"
        )
    
    # Create audio producer with selected voice
    audio_producer = create_audio_producer(SELECTED_VOICE_ID)
    
    audio_prompt = f"""
    Generate a professional podcast audio for Markets Daily by Firmi:
    
    Topic: {company_query}
    
    Script (must start with 'Welcome to Markets Daily by Firmi'):
    {podcast_script}
    
    Please use the ElevenLabs tool to generate high-quality audio.
    """
    
    try:
        response = await audio_producer.arun(audio_prompt)
        
        # Save audio if available
        if response.audio and len(response.audio) > 0:
            save_dir = "podcast_audio"
            os.makedirs(save_dir, exist_ok=True)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{save_dir}/{company_query.replace(' ', '_')}_{timestamp}.mp3"
            
            try:
                write_audio_to_file(
                    audio=response.audio[0].content,
                    filename=filename
                )
                output_message = f"✅ Podcast audio generated successfully!\nFile: {filename}\n\n{response.content}"
            except Exception as e:
                output_message = f"⚠️ Audio generation completed but file save failed: {str(e)}\n\n{response.content}"
        else:
            output_message = f"Audio generation response:\n{response.content}"
        
        return StepOutput(content=output_message)
    except Exception as e:
        return StepOutput(
            content=f"⚠️ Audio generation failed: {str(e)}\n\nPodcast Script:\n{podcast_script}"
        )

audio_generation_step = Step(
    name="Audio Generation",
    executor=audio_generation_function,
    description="Generate podcast audio using Eleven Labs",
)

# =====================================================
# STEP 5: CREATE COMPLETE WORKFLOW
# =====================================================

podcast_creation_workflow = Workflow(
    name="Financial Podcast Creation Workflow",
    description="End-to-end workflow for creating investment research podcasts from earnings reports and brokerage analysis",
    db=SqliteDb(
        session_table="podcast_workflow_session",
        db_file="tmp/podcast_workflow.db",
    ),
    steps=[
        research_analysis_step,
        synthesis_step,
        notion_step,
        podcast_script_step,
        audio_generation_step,
    ],
)

# =====================================================
# STEP 6: HELPER FUNCTIONS
# =====================================================

async def add_investor_presentation(file_path: str = None, url: str = None, name: str = None):
    """Add a quarterly earnings report or investor presentation to the knowledge base"""
    if file_path:
        pdf_reader = PDFReader(chunk_size=1500, chunk_overlap=200)
        await investor_presentations_kb.add_content_async(
            path=file_path,
            reader=pdf_reader,
            metadata={
                "source": "investor_presentation",
                "name": name or f"Investor Presentation - {Path(file_path).stem}",
                "date_added": datetime.now().isoformat(),
            }
        )
        print(f"✅ Added investor presentation from file: {file_path}")
    elif url:
        await investor_presentations_kb.add_content_async(
            url=url,
            metadata={
                "source": "investor_presentation_url",
                "name": name or "Investor Presentation",
                "date_added": datetime.now().isoformat(),
            }
        )
        print(f"✅ Added investor presentation from URL: {url}")

async def add_brokerage_report(file_path: str = None, url: str = None, name: str = None):
    """Add a brokerage report to the knowledge base"""
    if file_path:
        pdf_reader = PDFReader(chunk_size=1500, chunk_overlap=200)
        await brokerage_reports_kb.add_content_async(
            path=file_path,
            reader=pdf_reader,
            metadata={
                "source": "brokerage_report",
                "name": name or f"Brokerage Report - {Path(file_path).stem}",
                "date_added": datetime.now().isoformat(),
            }
        )
        print(f"✅ Added brokerage report from file: {file_path}")
    elif url:
        await brokerage_reports_kb.add_content_async(
            url=url,
            metadata={
                "source": "brokerage_report_url",
                "name": name or "Brokerage Report",
                "date_added": datetime.now().isoformat(),
            }
        )
        print(f"✅ Added brokerage report from URL: {url}")

async def create_podcast(company_name: str, session_id: str = None):
    """Run the complete workflow to create a podcast"""
    if not session_id:
        session_id = f"podcast_{company_name.replace(' ', '_')}_{uuid4()}"
    
    print(f"\n{'='*60}")
    print(f"🎙️  Creating Podcast for: {company_name}")
    print(f"{'='*60}\n")
    
    await podcast_creation_workflow.aprint_response(
        input=company_name,
        session_id=session_id,
        markdown=True,
        stream=True,
    )

# =====================================================
# STEP 7: EXAMPLE USAGE
# =====================================================

async def main():
    """
    Interactive podcast creation workflow
    """
    
    print("\n" + "="*60)
    print("🎙️  Markets Daily by Firmi - Podcast Creation System")
    print("="*60 + "\n")
    
    # Check available documents
    investor_dir = Path("reports/investor_presentations")
    brokerage_dir = Path("reports/brokerage_reports")
    
    # Create directories if they don't exist
    investor_dir.mkdir(parents=True, exist_ok=True)
    brokerage_dir.mkdir(parents=True, exist_ok=True)
    
    investor_pdfs = list(investor_dir.glob("*.pdf"))
    brokerage_pdfs = list(brokerage_dir.glob("*.pdf"))
    
    # Interactive selection
    print("📁 Available Documents:")
    print("-" * 60)
    
    if investor_pdfs:
        print(f"\n📊 Investor Presentations ({len(investor_pdfs)} files):")
        for i, pdf in enumerate(investor_pdfs, 1):
            print(f"   {i}. {pdf.name}")
    else:
        print(f"\n⚠️  No investor presentations found in {investor_dir}")
    
    if brokerage_pdfs:
        print(f"\n📈 Brokerage Reports ({len(brokerage_pdfs)} files):")
        for i, pdf in enumerate(brokerage_pdfs, 1):
            print(f"   {i}. {pdf.name}")
    else:
        print(f"\n⚠️  No brokerage reports found in {brokerage_dir}")
    
    if not investor_pdfs and not brokerage_pdfs:
        print("\n❌ No documents found!")
        print(f"   Please add PDF files to:")
        print(f"   - {investor_dir}")
        print(f"   - {brokerage_dir}")
        return
    
    # Ask user what to analyze
    print("\n" + "-" * 60)
    print("What would you like to analyze?")
    print("-" * 60)
    print("1. Investor Presentations only")
    print("2. Brokerage Reports only")
    print("3. Both (Comprehensive Analysis)")
    print("4. Exit")
    
    choice = input("\nEnter your choice (1-4): ").strip()
    
    if choice == "4":
        print("\n👋 Goodbye!")
        return
    
    # Add documents based on choice
    print("\n" + "="*60)
    print("📚 Loading Documents...")
    print("="*60 + "\n")
    
    analyze_investor = choice in ["1", "3"]
    analyze_brokerage = choice in ["2", "3"]
    
    if analyze_investor and investor_pdfs:
        print("📊 Adding investor presentations...")
        for pdf in investor_pdfs:
            await add_investor_presentation(
                file_path=str(pdf),
                name=f"Investor Presentation - {pdf.stem}"
            )
    
    if analyze_brokerage and brokerage_pdfs:
        print("\n📈 Adding brokerage reports...")
        for pdf in brokerage_pdfs:
            await add_brokerage_report(
                file_path=str(pdf),
                name=f"Brokerage Report - {pdf.stem}"
            )
    
    # Get company/topic name
    print("\n" + "-" * 60)
    company_name = input("Enter company/topic name for analysis: ").strip()
    if not company_name:
        company_name = "Investment Research Analysis"
    
    # Voice selection for podcast
    print("\n" + "-" * 60)
    print("🎙️  Select Voice for Podcast Audio:")
    print("-" * 60)
    print("1. Professional Male (Rachel - Default)")
    print("2. Professional Female (Bella)")
    print("3. Narrative Male (Adam)")
    print("4. Professional Female (Elli)")
    print("5. Custom (Enter Voice ID)")
    
    voice_choice = input("\nEnter voice choice (1-5): ").strip()
    
    # Voice ID mapping
    voice_map = {
        "1": "21m00Tcm4TlvDq8ikWAM",  # Rachel
        "2": "EXAVITQu4vr4xnSDxMaL",  # Bella
        "3": "pNInz6obpgDQGcFmaJgB",  # Adam
        "4": "MF3mGyEYCl7XYWbV9V6O",  # Elli
    }
    
    global SELECTED_VOICE_ID
    if voice_choice in voice_map:
        SELECTED_VOICE_ID = voice_map[voice_choice]
        print(f"✅ Voice selected!")
    elif voice_choice == "5":
        custom_voice = input("Enter custom voice ID: ").strip()
        if custom_voice:
            SELECTED_VOICE_ID = custom_voice
            print(f"✅ Custom voice set: {custom_voice}")
    else:
        print(f"⚠️  Invalid choice, using default voice")
    
    # Create detailed analysis query based on selection
    if choice == "1":
        analysis_query = f"""
        Analyze the investor presentations for {company_name} in your knowledge base.
        
        Provide comprehensive JP Morgan-style analysis covering:
        1. Executive Summary
        2. Company Overview
        3. Financial Performance Analysis
        4. Strategic Assessment
        5. Growth Drivers and Opportunities
        6. Risk Assessment
        7. Management Quality
        8. Valuation Considerations
        9. Future Outlook
        10. Investment Thesis
        
        Search your knowledge base thoroughly and provide detailed insights based on the presentations.
        """
    elif choice == "2":
        analysis_query = f"""
        Analyze the brokerage reports for {company_name} in your knowledge base.
        
        Provide comprehensive JP Morgan-style analysis covering:
        1. Executive Summary
        2. Market Overview
        3. Sector Analysis
        4. Company Highlights
        5. Financial Metrics
        6. Risks and Challenges
        7. Future Outlook
        8. Investment Recommendations
        9. Additional Insights
        
        Search your knowledge base thoroughly and provide detailed insights from the reports.
        """
    else:  # Both
        analysis_query = f"""
        Analyze both investor presentations and brokerage reports for {company_name}.
        
        Equity Analyst: Search investor presentations and provide 10-section analysis.
        Brokerage Analyst: Search brokerage reports and provide 9-section analysis.
        
        Provide comprehensive insights from both knowledge bases and synthesize the findings.
        """
    
    # Create podcast
    print("\n" + "="*60)
    print(f"🎙️  Creating Podcast for: {company_name}")
    print("="*60 + "\n")
    
    await podcast_creation_workflow.aprint_response(
        input=analysis_query,
        session_id=f"{company_name.replace(' ', '_')}_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
        markdown=True,
        stream=True,
    )
    
    print("\n" + "="*60)
    print("✅ Markets Daily by Firmi - Podcast Complete!")
    print("="*60)
    print(f"📄 Transcript saved to Notion: {os.getenv('NOTION_PAGE_ID', '2a2f4fd993ce801aa971cb00c5eef6a8')}")
    print(f"🎙️  Audio file saved to: podcast_audio/")
    print(f"🔊 Voice used: {SELECTED_VOICE_ID}")
    print("="*60 + "\n")

if __name__ == "__main__":
    """
    Setup Requirements:
    
    1. Install dependencies:
       pip install agno sqlalchemy openai anthropic notion-client
    
    2. Set environment variables in .env file:
       OPENAI_API_KEY=your_key
       ANTHROPIC_API_KEY=your_key
       ELEVEN_LABS_API_KEY=your_key (optional)
       ELEVEN_LABS_VOICE_ID=voice_id (optional)
       NOTION_API_KEY=your_key (optional)
       NOTION_DATABASE_ID=your_database_id (optional)
    
    3. Create folders for reports:
       reports/investor_presentations/
       reports/brokerage_reports/
    
    4. Add PDF files to the folders above
    
    5. Run the script:
       python podcast_creation_workflow.py
    """
    
    asyncio.run(main())
