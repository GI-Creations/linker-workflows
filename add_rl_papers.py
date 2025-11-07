"""
Add RL Papers to Knowledge Base
Automatically adds your Reinforcement Learning papers
"""

import asyncio
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

from agno.knowledge import Knowledge
from agno.knowledge.embedder.openai import OpenAIEmbedder
from agno.knowledge.reader.pdf_reader import PDFReader
from agno.vectordb.lancedb import LanceDb, SearchType
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.db.sqlite import SqliteDb

async def add_rl_papers():
    """Add your RL papers to knowledge base."""
    
    print("🚀 Adding RL Papers to Knowledge Base")
    print("="*60)
    
    # Configuration
    KB_NAME = "RL Research Papers"
    KB_DESCRIPTION = "Reinforcement Learning papers on LLM reasoning and experience"
    RESEARCH_AREA = "reinforcement_learning"
    TABLE_NAME = "rl_research_papers"
    
    print(f"\n📝 Configuration:")
    print(f"   Name: {KB_NAME}")
    print(f"   Description: {KB_DESCRIPTION}")
    print(f"   Research Area: {RESEARCH_AREA}")
    
    # Find papers
    print(f"\n📁 Finding Papers...")
    papers_dir = Path("papers")
    pdf_files = list(papers_dir.glob("**/*.pdf"))
    
    if not pdf_files:
        print("❌ No PDF files found!")
        return
    
    print(f"✅ Found {len(pdf_files)} papers:")
    for i, paper in enumerate(pdf_files, 1):
        print(f"   {i}. {paper.name}")
    
    # Create knowledge base
    print(f"\n📚 Creating Knowledge Base...")
    kb = Knowledge(
        vector_db=LanceDb(
            table_name=TABLE_NAME,
            uri=f"tmp/lancedb/{TABLE_NAME}",
            search_type=SearchType.hybrid,
            embedder=OpenAIEmbedder(
                id="text-embedding-3-small",
                dimensions=1536
            ),
        ),
    )
    print("✅ Knowledge base created")
    
    # Add papers
    print(f"\n📄 Adding Papers (this may take a few minutes)...")
    
    research_reader = PDFReader(
        chunk_size=1500,
        chunk_overlap=200,
        extract_images=True,
        extract_tables=True
    )
    
    papers_data = []
    for pdf_file in pdf_files:
        papers_data.append({
            "path": str(pdf_file),
            "metadata": {
                "source": "user_upload",
                "kb_name": KB_NAME,
                "kb_description": KB_DESCRIPTION,
                "document_type": "research_paper",
                "research_area": RESEARCH_AREA,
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
    
    # Create agent
    print(f"\n🤖 Creating Specialized Agent...")
    
    db = SqliteDb(
        db_file=f"tmp/{TABLE_NAME}.db",
        session_table="research_sessions",
        knowledge_table="research_knowledge",
    )
    
    agent = Agent(
        name="RL Research Analyst",
        role="Analyze reinforcement learning papers for LLM reasoning",
        model=OpenAIChat(id="gpt-4o"),
        knowledge=kb,
        search_knowledge=True,
        db=db,
        instructions=[
            "You are an expert in reinforcement learning and LLM reasoning.",
            "Analyze papers on RL techniques for large language models.",
            "Focus on methodologies, experimental results, and innovations.",
            "Always cite specific papers when referencing content.",
            "Identify key contributions and future research directions."
        ],
        markdown=True,
    )
    
    print(f"✅ Agent created: {agent.name}")
    
    # Test the agent
    print(f"\n🔍 Testing Knowledge Base...")
    test_queries = [
        "What papers do I have in my knowledge base?",
        "Summarize the main RL techniques discussed in my papers",
        "What are the key findings about RL for LLM reasoning?"
    ]
    
    for i, query in enumerate(test_queries[:2], 1):
        print(f"\n📝 Test Query {i}: {query}")
        print("-"*60)
        try:
            response = await agent.arun(query)
            print(f"Response: {response.content[:400]}...")
        except Exception as e:
            print(f"❌ Error: {e}")
    
    # Summary
    print(f"\n" + "="*60)
    print(f"✅ Knowledge Base '{KB_NAME}' Created Successfully!")
    print("="*60)
    print(f"📊 Summary:")
    print(f"   • Papers: {len(pdf_files)}")
    print(f"   • Agent: {agent.name}")
    print(f"   • Table: {TABLE_NAME}")
    print(f"   • Database: tmp/lancedb/{TABLE_NAME}/")
    
    print(f"\n🔧 How to Use:")
    print(f"   # Query your papers:")
    print(f"   python -c \"import asyncio; from add_rl_papers import agent; asyncio.run(agent.arun('Your question'))\"")
    
    return kb, agent

if __name__ == "__main__":
    asyncio.run(add_rl_papers())
