"""
Quick Start: Add Research Papers to Knowledge Base

Simple script to add your papers and create custom knowledge bases
"""

import asyncio
import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

from agno.knowledge import Knowledge
from agno.knowledge.embedder.openai import OpenAIEmbedder
from agno.knowledge.reader.pdf_reader import PDFReader
from agno.vectordb.lancedb import LanceDb, SearchType
from agno.agent import Agent
from agno.models.openai import OpenAIChat

async def add_papers_quick():
    """Quick method to add papers and create knowledge base."""
    
    print("🚀 Quick Add Research Papers")
    print("="*50)
    
    # Step 1: Choose your knowledge base details
    print("\n📝 Step 1: Configure Your Knowledge Base")
    kb_name = input("   Knowledge Base Name (e.g., 'My ML Research'): ").strip()
    if not kb_name:
        kb_name = "My Research Papers"
    
    kb_description = input("   Description (e.g., 'Collection of ML papers'): ").strip()
    if not kb_description:
        kb_description = "My personal research paper collection"
    
    research_area = input("   Research Area (e.g., 'machine_learning'): ").strip()
    if not research_area:
        research_area = "general"
    
    # Create table name from kb_name
    table_name = kb_name.lower().replace(" ", "_").replace("'", "")
    
    print(f"\n✅ Creating: {kb_name}")
    print(f"   Description: {kb_description}")
    print(f"   Research Area: {research_area}")
    print(f"   Table: {table_name}")
    
    # Step 2: Create knowledge base
    kb = Knowledge(
        vector_db=LanceDb(
            table_name=table_name,
            uri=f"tmp/lancedb/{table_name}",
            search_type=SearchType.hybrid,
            embedder=OpenAIEmbedder(
                id="text-embedding-3-small",
                dimensions=1536
            ),
        ),
    )
    
    # Step 3: Find papers
    print("\n📁 Step 3: Finding Your Papers")
    
    # Check common directories
    directories = ["papers", "my_research", "documents", "research"]
    all_papers = []
    
    for directory in directories:
        if Path(directory).exists():
            papers = list(Path(directory).glob("**/*.pdf"))
            all_papers.extend([str(p) for p in papers])
            print(f"   Found {len(papers)} papers in {directory}/")
    
    if not all_papers:
        print("❌ No PDF papers found!")
        print("\n💡 Please add PDF files to one of these directories:")
        for directory in directories:
            print(f"   - {directory}/")
        return
    
    print(f"\n📄 Found {len(all_papers)} total papers:")
    for i, paper in enumerate(all_papers[:10], 1):  # Show first 10
        print(f"   {i}. {Path(paper).name}")
    if len(all_papers) > 10:
        print(f"   ... and {len(all_papers) - 10} more papers")
    
    # Step 4: Add papers
    print(f"\n📚 Step 4: Adding Papers to Knowledge Base")
    print("   (This may take a few minutes...)")
    
    research_reader = PDFReader(
        chunk_size=1500,
        chunk_overlap=200,
        extract_images=True,
        extract_tables=True
    )
    
    papers_data = []
    for paper_path in all_papers:
        papers_data.append({
            "path": paper_path,
            "metadata": {
                "source": "user_upload",
                "kb_name": kb_name,
                "kb_description": kb_description,
                "document_type": "research_paper",
                "research_area": research_area,
                "upload_date": "2024-01-15"
            },
            "reader": research_reader
        })
    
    try:
        await kb.add_contents_async(papers_data)
        print(f"✅ Successfully added {len(papers_data)} papers!")
    except Exception as e:
        print(f"❌ Error adding papers: {e}")
        return
    
    # Step 5: Create agent
    print(f"\n🤖 Step 5: Creating Specialized Agent")
    
    agent = Agent(
        name=f"{kb_name} Analyst",
        role=f"Analyze papers from {kb_name}",
        model=OpenAIChat(id="gpt-4o"),
        knowledge=kb,
        search_knowledge=True,
        instructions=[
            f"You are an expert in {research_area} research.",
            f"Analyze papers from the {kb_name} knowledge base.",
            "Focus on methodologies, findings, and contributions.",
            "Always cite specific papers when referencing content.",
            "Provide clear and helpful analysis."
        ],
        markdown=True,
    )
    
    print(f"✅ Agent created: {agent.name}")
    
    # Step 6: Test the agent
    print(f"\n🔍 Step 6: Testing Your Knowledge Base")
    test_query = input("   Enter a test query (or press Enter for default): ").strip()
    if not test_query:
        test_query = "What are the main research topics in my papers?"
    
    print(f"\n📝 Query: {test_query}")
    print("   Processing...")
    
    try:
        response = await agent.arun(test_query)
        print(f"\n📊 Response:")
        print(response.content[:800] + "..." if len(response.content) > 800 else response.content)
    except Exception as e:
        print(f"❌ Error querying agent: {e}")
    
    # Summary
    print(f"\n" + "="*50)
    print(f"✅ Knowledge Base '{kb_name}' Created Successfully!")
    print("="*50)
    print(f"📊 Summary:")
    print(f"   • Name: {kb_name}")
    print(f"   • Description: {kb_description}")
    print(f"   • Papers: {len(all_papers)}")
    print(f"   • Agent: {agent.name}")
    print(f"   • Table: {table_name}")
    
    print(f"\n💾 Saved to:")
    print(f"   • Vector DB: tmp/lancedb/{table_name}/")
    print(f"   • Agent: Ready to use")
    
    print(f"\n🔧 How to Use:")
    print(f"   1. Import: from add_papers_guide import create_custom_knowledge_base")
    print(f"   2. Create: kb = create_custom_knowledge_base('{kb_name}', '{kb_description}', '{table_name}')")
    print(f"   3. Query: Use the agent above or create new ones")
    
    return kb, agent

if __name__ == "__main__":
    asyncio.run(add_papers_quick())
