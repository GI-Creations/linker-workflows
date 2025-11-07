"""
HR Resume Screener - Screen candidates against Notion job descriptions

Upload resumes to resumes/ folder and screen against job descriptions from Notion
"""

import os
import asyncio
from pathlib import Path
from dotenv import load_dotenv
import requests
import pandas as pd
from agno.knowledge import Knowledge
from agno.knowledge.embedder.openai import OpenAIEmbedder
from agno.knowledge.reader.pdf_reader import PDFReader
from agno.vectordb.lancedb import LanceDb, SearchType
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.models.anthropic import Claude

load_dotenv()

# Configuration
RESUMES_DIR = "resumes"
NOTION_TOKEN = os.getenv("NOTION_API_KEY")

def fetch_notion_jd(page_id: str) -> str:
    """Fetch job description from Notion page."""
    headers = {
        "Authorization": f"Bearer {NOTION_TOKEN}",
        "Notion-Version": "2022-06-28"
    }
    
    # First, get page properties (for title)
    page_url = f"https://api.notion.com/v1/pages/{page_id}"
    page_response = requests.get(page_url, headers=headers)
    if page_response.status_code != 200:
        raise Exception(f"Failed to fetch Notion page: {page_response.text}")
    
    page_data = page_response.json()
    jd_text = ""
    
    # Extract title from properties
    for prop_name, prop_data in page_data.get("properties", {}).items():
        if prop_data["type"] == "title":
            for text_item in prop_data["title"]:
                jd_text += "# " + text_item.get("plain_text", "") + "\n\n"
    
    # Fetch page blocks (actual content)
    blocks_url = f"https://api.notion.com/v1/blocks/{page_id}/children"
    blocks_response = requests.get(blocks_url, headers=headers)
    
    if blocks_response.status_code != 200:
        raise Exception(f"Failed to fetch Notion blocks: {blocks_response.text}")
    
    blocks_data = blocks_response.json()
    
    # Extract text from blocks
    for block in blocks_data.get("results", []):
        block_type = block.get("type")
        
        if block_type == "paragraph":
            for text_item in block.get("paragraph", {}).get("rich_text", []):
                jd_text += text_item.get("plain_text", "")
            jd_text += "\n\n"
        
        elif block_type == "heading_1":
            for text_item in block.get("heading_1", {}).get("rich_text", []):
                jd_text += "# " + text_item.get("plain_text", "") + "\n\n"
        
        elif block_type == "heading_2":
            for text_item in block.get("heading_2", {}).get("rich_text", []):
                jd_text += "## " + text_item.get("plain_text", "") + "\n\n"
        
        elif block_type == "heading_3":
            for text_item in block.get("heading_3", {}).get("rich_text", []):
                jd_text += "### " + text_item.get("plain_text", "") + "\n\n"
        
        elif block_type == "bulleted_list_item":
            for text_item in block.get("bulleted_list_item", {}).get("rich_text", []):
                jd_text += "- " + text_item.get("plain_text", "") + "\n"
        
        elif block_type == "numbered_list_item":
            for text_item in block.get("numbered_list_item", {}).get("rich_text", []):
                jd_text += "1. " + text_item.get("plain_text", "") + "\n"
        
        elif block_type == "code":
            for text_item in block.get("code", {}).get("rich_text", []):
                jd_text += text_item.get("plain_text", "") + "\n"
    
    return jd_text.strip() or "No job description found"

async def screen_resumes(jd_text: str):
    """Screen resumes against job description."""
    print(f"\n📄 Processing resumes...")
    
    # Create knowledge base
    kb = Knowledge(
        vector_db=LanceDb(
            table_name="resumes",
            uri="tmp/lancedb/resumes",
            search_type=SearchType.hybrid,
            embedder=OpenAIEmbedder(id="text-embedding-3-small", dimensions=1536),
        ),
    )
    
    # Check resumes directory
    resumes_dir = Path(RESUMES_DIR)
    if not resumes_dir.exists():
        os.makedirs(RESUMES_DIR)
        print(f"📁 Created {RESUMES_DIR} directory")
        print("💡 Please add PDF resumes to the resumes/ folder")
        return "❌ No resumes found. Add PDF files to resumes/ folder."
    
    # Find PDF files
    pdf_files = [f for f in resumes_dir.glob("*.pdf") if f.is_file()]
    if not pdf_files:
        print("❌ No PDF resumes found")
        print("💡 Please add PDF resumes to the resumes/ folder")
        return "❌ No resumes found. Add PDF files to resumes/ folder."
    
    print(f"✅ Found {len(pdf_files)} resumes:")
    for i, pdf in enumerate(pdf_files, 1):
        print(f"   {i}. {pdf.name}")
    
    # Add resumes to knowledge base
    print(f"\n📚 Adding resumes to knowledge base...")
    pdf_reader = PDFReader(chunk_size=1500, chunk_overlap=200)
    
    successful_uploads = 0
    for pdf_file in pdf_files:
        try:
            print(f"   📄 Processing: {pdf_file.name}")
            await kb.add_content_async(
                path=str(pdf_file),
                reader=pdf_reader,
                metadata={"filename": pdf_file.name, "candidate": pdf_file.stem}
            )
            print(f"   ✅ Added: {pdf_file.name}")
            successful_uploads += 1
        except Exception as e:
            print(f"   ❌ Error adding {pdf_file.name}: {e}")
            print(f"   📍 Full error details: {repr(e)}")
            # Continue with other files even if one fails
    
    if successful_uploads == 0:
        return "❌ No resumes were successfully added to the knowledge base. Cannot proceed with screening."
    
    print(f"\n✅ Successfully added {successful_uploads} out of {len(pdf_files)} resumes")
    
    # Create screening agent
    print(f"\n🤖 Creating screening agent...")
    agent = Agent(
        name="HR Screening Agent",
        role="Match resumes to job requirements",
        model=Claude(),
        knowledge=kb,
        search_knowledge=True,
        instructions=[
            f"Job Description:\n{jd_text}\n\n",
            "You have access to a knowledge base containing candidate resumes.",
            "Search through ALL resumes in your knowledge base and analyze each one against this job description using these 5 evaluation factors:",
            "",
            "1. ROLE-SPECIFIC EXPERIENCE MATCH:",
            "   - Has held exact target role title in last 2 positions",
            "   - Has held functionally equivalent roles",
            "   - Years of experience in specific function (0-2, 3-5, 6-10, 10+)",
            "   - Has managed similar scope (team size, budget, product lines)",
            "   - Experience at similar company stage (startup, growth, enterprise)",
            "   - Has owned end-to-end responsibilities vs contributing role",
            "",
            "2. TECHNICAL/FUNCTIONAL COMPETENCY COVERAGE:",
            "   - Number of must-have skills explicitly mentioned",
            "   - Depth indicators: 'expert,' 'led,' 'architected' vs 'exposure to'",
            "   - Demonstrated implementation: shipped products, measurable outcomes",
            "   - Scale of work: size of systems built, users impacted, revenue influenced",
            "   - Tool/technology recency: current versions vs legacy systems",
            "   - Certifications or formal training",
            "   - Evidence of continuous skill development",
            "",
            "3. INDUSTRY & DOMAIN EXPERTISE:",
            "   - Years worked in target industry",
            "   - Multiple companies within same industry",
            "   - Experience with industry-specific regulations/compliance",
            "   - Familiarity with industry tools, platforms, methodologies",
            "   - Domain-specific terminology usage",
            "   - Industry thought leadership: publications, speaking engagements",
            "   - Adjacent industry experience with transferable context",
            "   - Client/customer base alignment with target market",
            "",
            "4. CAREER VELOCITY & TRAJECTORY:",
            "   - Promotions received within same company",
            "   - Expanding scope of responsibility over time",
            "   - Progressive job title advancement across companies",
            "   - Tenure patterns: stability (2-4 years) vs job hopping vs stagnation",
            "   - Company tier progression: moving to more prestigious brands",
            "   - Density of achievements per role (3+ quantified accomplishments)",
            "   - Speed of impact: early wins, rapid ramp-up indicators",
            "   - Career pivots handled successfully",
            "",
            "5. CULTURAL & SOFT SKILL SIGNALS:",
            "   - Leadership mentions: 'led team of X,' 'mentored,' 'managed stakeholders'",
            "   - Cross-functional collaboration: worked with multiple departments",
            "   - Communication quality: clear bullet points, logical structure",
            "   - Proactive initiative: launched programs, drove improvements",
            "   - Problem-solving examples: overcame challenges, resolved conflicts",
            "   - Team building: hiring, developing talent, creating culture",
            "   - External presence: speaking, writing, open source contributions",
            "   - Passion indicators: side projects, relevant volunteer work",
            "   - Adaptability: handled change, learned new domains, stretch assignments",
            "",
            "For each candidate, provide:",
            "- Overall Fit Score (0-100) based on all 5 factors",
            "- Detailed analysis for each of the 5 evaluation factors",
            "- Top 3 strengths and top 3 gaps",
            "- Hiring recommendation (Strong Yes/Yes/Maybe/No/Strong No)",
            "",
            "Format as a comprehensive analysis with clear sections for each candidate.",
            "IMPORTANT: Do NOT ask for resumes to be provided - they are already in your knowledge base."
        ],
        markdown=True
    )
    
    # Screen candidates
    print(f"\n🔍 Screening candidates...")
    try:
        response = await agent.arun("Screen all candidates against the job description")
        results = response.content
        
        # Save results to file
        timestamp = pd.Timestamp.now().strftime("%Y%m%d_%H%M%S")
        output_file = f"screening_results_{timestamp}.md"
        
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(f"# HR Resume Screening Results\n\n")
            f.write(f"**Job Description:** Product Manager, Developer Platform\n")
            f.write(f"**Screening Date:** {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"**Candidates Evaluated:** {len(pdf_files)}\n\n")
            f.write("---\n\n")
            f.write(results)
        
        print(f"\n💾 Results saved to: {output_file}")
        return results
    except Exception as e:
        return f"❌ Screening error: {e}"

async def main():
    """Main HR screening workflow."""
    print("\n🎯 HR Resume Screener")
    print("=" * 60)
    
    # Check Notion token
    if not NOTION_TOKEN:
        print("❌ NOTION_API_KEY not found in .env file")
        print("💡 Add this to your .env file: NOTION_API_KEY=your_notion_integration_token")
        return
    
    # Get Notion page ID
    page_id = input("\n🔗 Enter Notion Page ID for Job Description: ").strip()
    if not page_id:
        print("❌ Notion Page ID required")
        return
    
    # Fetch JD from Notion
    print(f"\n📋 Fetching Job Description from Notion...")
    try:
        jd_text = fetch_notion_jd(page_id)
        if not jd_text or jd_text == "No job description found":
            print("⚠️  No job description text found in the Notion page")
            print("💡 Make sure the page has text content in a text, title, or rich text property")
            return
        print(f"✅ Job Description loaded ({len(jd_text)} characters)")
        print(f"📄 Preview: {jd_text[:200]}...")
    except Exception as e:
        print(f"❌ Error fetching job description: {e}")
        print("💡 Make sure:")
        print("   - Your NOTION_TOKEN is correct")
        print("   - The page ID is correct")
        print("   - The token has access to the page")
        return
    
    # Screen resumes
    results = await screen_resumes(jd_text)
    
    print(f"\n📊 Screening Results:")
    print("=" * 60)
    print(results)
    print("=" * 60)

if __name__ == "__main__":
    asyncio.run(main())
