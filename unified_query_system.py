"""
Unified Query System - Query ANY Knowledge Base

This system allows you to query all your knowledge bases from one place:
- Your RL papers
- ArXiv papers
- Any other knowledge bases you create
"""

import asyncio
from pathlib import Path
from typing import List, Dict, Any
from dotenv import load_dotenv

load_dotenv()

from agno.knowledge import Knowledge
from agno.knowledge.embedder.openai import OpenAIEmbedder
from agno.knowledge.reader.pdf_reader import PDFReader
from agno.knowledge.reader.arxiv_reader import ArxivReader
from agno.vectordb.lancedb import LanceDb, SearchType
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.team import Team
from agno.db.sqlite import SqliteDb

# ============================================================================
# UNIFIED DATABASE
# ============================================================================

unified_db = SqliteDb(
    db_file="tmp/unified_research.db",
    session_table="unified_sessions",
    knowledge_table="unified_knowledge",
)

# ============================================================================
# KNOWLEDGE BASE 1: Your RL Papers
# ============================================================================

rl_papers_kb = Knowledge(
    vector_db=LanceDb(
        table_name="rl_papers",
        uri="tmp/lancedb/rl_papers",
        search_type=SearchType.hybrid,
        embedder=OpenAIEmbedder(
            id="text-embedding-3-small",
            dimensions=1536
        ),
    ),
)

# ============================================================================
# KNOWLEDGE BASE 2: ArXiv Papers
# ============================================================================

arxiv_papers_kb = Knowledge(
    vector_db=LanceDb(
        table_name="arxiv_papers",
        uri="tmp/lancedb/arxiv_papers",
        search_type=SearchType.hybrid,
        embedder=OpenAIEmbedder(
            id="text-embedding-3-small",
            dimensions=1536
        ),
    ),
)

# ============================================================================
# KNOWLEDGE BASE 3: All Papers Combined
# ============================================================================

all_papers_kb = Knowledge(
    vector_db=LanceDb(
        table_name="all_papers_combined",
        uri="tmp/lancedb/all_papers_combined",
        search_type=SearchType.hybrid,
        embedder=OpenAIEmbedder(
            id="text-embedding-3-small",
            dimensions=1536
        ),
    ),
)

# ============================================================================
# SPECIALIZED AGENTS FOR EACH KNOWLEDGE BASE
# ============================================================================

# Agent 1: RL Papers Analyst
rl_papers_agent = Agent(
    name="RL Papers Analyst",
    role="Analyze your personal RL papers",
    model=OpenAIChat(id="gpt-4o"),
    knowledge=rl_papers_kb,
    search_knowledge=True,
    db=unified_db,
    instructions=[
        "You analyze papers from the user's personal RL collection.",
        "Focus on reinforcement learning techniques for LLM reasoning.",
        "Always cite specific papers and page numbers.",
        "Identify methodologies, findings, and contributions.",
    ],
    markdown=True,
    add_name_to_context=True,
)

# Agent 2: ArXiv Papers Researcher
arxiv_papers_agent = Agent(
    name="ArXiv Papers Researcher",
    role="Analyze recent ArXiv papers",
    model=OpenAIChat(id="gpt-4o"),
    knowledge=arxiv_papers_kb,
    search_knowledge=True,
    db=unified_db,
    instructions=[
        "You analyze recent preprints from ArXiv.",
        "Focus on state-of-the-art methods and emerging trends.",
        "Identify recent advances and novel approaches.",
        "Always include ArXiv IDs when referencing papers.",
    ],
    markdown=True,
    add_name_to_context=True,
)

# Agent 3: All Papers Analyst
all_papers_agent = Agent(
    name="All Papers Analyst",
    role="Analyze all papers across all knowledge bases",
    model=OpenAIChat(id="gpt-4o"),
    knowledge=all_papers_kb,
    search_knowledge=True,
    db=unified_db,
    instructions=[
        "You analyze papers from all knowledge bases.",
        "Synthesize information across personal and ArXiv papers.",
        "Compare methodologies and findings from different sources.",
        "Provide comprehensive analysis with proper citations.",
    ],
    markdown=True,
    add_name_to_context=True,
)

# Agent 4: Comparative Analyst
comparative_agent = Agent(
    name="Comparative Analyst",
    role="Compare findings across all knowledge bases",
    model=OpenAIChat(id="gpt-4o"),
    db=unified_db,
    instructions=[
        "You synthesize information from multiple knowledge bases.",
        "Compare methodologies, results, and conclusions.",
        "Identify consensus views and conflicting findings.",
        "Highlight research gaps and opportunities.",
    ],
    markdown=True,
    add_name_to_context=True,
)

# ============================================================================
# RESEARCH TEAM - Query All Knowledge Bases Together
# ============================================================================

research_team = Team(
    name="Unified Research Team",
    model=OpenAIChat(id="gpt-4o"),
    members=[
        rl_papers_agent,
        arxiv_papers_agent,
        all_papers_agent,
        comparative_agent,
    ],
    instructions=[
        "You coordinate a team of research specialists.",
        "For any query:",
        "1. Consult RL Papers Analyst for personal papers",
        "2. Consult ArXiv Researcher for recent developments",
        "3. Use All Papers Analyst for comprehensive view",
        "4. Use Comparative Analyst to synthesize findings",
        "Always provide comprehensive analysis with citations.",
    ],
    show_members_responses=True,
    markdown=True,
)

# ============================================================================
# HELPER FUNCTIONS
# ============================================================================

async def add_local_papers_to_kb():
    """Add your local RL papers to the knowledge base."""
    
    print("📁 Adding Local RL Papers...")
    
    papers_dir = Path("papers")
    pdf_files = list(papers_dir.glob("**/*.pdf"))
    
    if not pdf_files:
        print("⚠️  No local papers found")
        return False
    
    print(f"   Found {len(pdf_files)} papers")
    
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
                "source": "local_papers",
                "kb_name": "RL Papers",
                "document_type": "research_paper",
                "research_area": "reinforcement_learning"
            },
            "reader": research_reader
        })
    
    try:
        await rl_papers_kb.add_contents_async(papers_data)
        await all_papers_kb.add_contents_async(papers_data)
        print(f"✅ Added {len(papers_data)} local papers")
        return True
    except Exception as e:
        print(f"❌ Error: {e}")
        return False


async def add_arxiv_papers_to_kb(topics: List[str], max_results: int = 5):
    """Add ArXiv papers to the knowledge base."""
    
    print(f"📥 Adding ArXiv Papers...")
    
    arxiv_reader = ArxivReader(max_results=max_results)
    
    for topic in topics:
        print(f"   Searching: {topic}")
        try:
            await arxiv_papers_kb.add_content_async(
                topics=[topic],
                reader=arxiv_reader,
                metadata={
                    "source": "arxiv",
                    "kb_name": "ArXiv Papers",
                    "document_type": "preprint",
                    "topic": topic
                }
            )
            
            await all_papers_kb.add_content_async(
                topics=[topic],
                reader=arxiv_reader,
                metadata={
                    "source": "arxiv",
                    "kb_name": "All Papers",
                    "document_type": "preprint",
                    "topic": topic
                }
            )
            print(f"   ✅ Added papers for: {topic}")
        except Exception as e:
            print(f"   ❌ Error for {topic}: {e}")
    
    return True


# ============================================================================
# QUERY FUNCTIONS - Query ANY Knowledge Base
# ============================================================================

async def query_rl_papers(question: str):
    """Query only your RL papers."""
    print(f"\n🔍 Querying RL Papers...")
    print(f"Question: {question}\n")
    response = await rl_papers_agent.arun(question)
    print(f"📊 Response:\n{response.content}\n")
    return response


async def query_arxiv_papers(question: str):
    """Query only ArXiv papers."""
    print(f"\n🔍 Querying ArXiv Papers...")
    print(f"Question: {question}\n")
    response = await arxiv_papers_agent.arun(question)
    print(f"📊 Response:\n{response.content}\n")
    return response


async def query_all_papers(question: str):
    """Query all papers across all knowledge bases."""
    print(f"\n🔍 Querying All Papers...")
    print(f"Question: {question}\n")
    response = await all_papers_agent.arun(question)
    print(f"📊 Response:\n{response.content}\n")
    return response


async def query_with_team(question: str):
    """Use the full research team for comprehensive analysis."""
    print(f"\n🔍 Querying Research Team (All Knowledge Bases)...")
    print(f"Question: {question}\n")
    response = await research_team.arun(question)
    print(f"📊 Team Response:\n{response.content}\n")
    return response


async def compare_across_knowledge_bases(question: str):
    """Compare findings across all knowledge bases."""
    print(f"\n🔍 Comparative Analysis Across All Knowledge Bases...")
    print(f"Question: {question}\n")
    response = await comparative_agent.arun(question)
    print(f"📊 Comparative Analysis:\n{response.content}\n")
    return response


# ============================================================================
# SETUP FUNCTION
# ============================================================================

async def setup_unified_system():
    """Set up the unified query system with all knowledge bases."""
    
    print("🚀 Setting Up Unified Query System")
    print("="*60)
    
    # Step 1: Add local papers
    print("\n📚 Step 1: Adding Local Papers")
    local_added = await add_local_papers_to_kb()
    
    # Step 2: Add ArXiv papers
    print("\n📚 Step 2: Adding ArXiv Papers")
    arxiv_topics = [
        "Reinforcement Learning for Large Language Models",
        "RL for LLM reasoning",
    ]
    arxiv_added = await add_arxiv_papers_to_kb(arxiv_topics, max_results=3)
    
    print("\n" + "="*60)
    print("✅ Unified Query System Ready!")
    print("="*60)
    print("\n📊 Available Knowledge Bases:")
    print("   1. RL Papers (your local papers)")
    print("   2. ArXiv Papers (recent preprints)")
    print("   3. All Papers Combined")
    print("\n🤖 Available Agents:")
    print("   1. RL Papers Analyst")
    print("   2. ArXiv Papers Researcher")
    print("   3. All Papers Analyst")
    print("   4. Comparative Analyst")
    print("   5. Research Team (uses all agents)")
    
    return local_added and arxiv_added


# ============================================================================
# INTERACTIVE QUERY INTERFACE
# ============================================================================

async def interactive_query():
    """Interactive interface to query any knowledge base."""
    
    print("\n🎯 Unified Query Interface")
    print("="*60)
    
    while True:
        print("\n📋 Choose Query Target:")
        print("   1. Query RL Papers only")
        print("   2. Query ArXiv Papers only")
        print("   3. Query All Papers")
        print("   4. Use Research Team (comprehensive)")
        print("   5. Comparative Analysis")
        print("   6. Exit")
        
        choice = input("\n   Enter choice (1-6): ").strip()
        
        if choice == "6":
            print("\n👋 Goodbye!")
            break
        
        if choice not in ["1", "2", "3", "4", "5"]:
            print("❌ Invalid choice")
            continue
        
        question = input("\n   Enter your question: ").strip()
        if not question:
            print("❌ No question provided")
            continue
        
        print("\n" + "="*60)
        
        try:
            if choice == "1":
                await query_rl_papers(question)
            elif choice == "2":
                await query_arxiv_papers(question)
            elif choice == "3":
                await query_all_papers(question)
            elif choice == "4":
                await query_with_team(question)
            elif choice == "5":
                await compare_across_knowledge_bases(question)
        except Exception as e:
            print(f"❌ Error: {e}")
        
        print("="*60)


# ============================================================================
# QUICK QUERY FUNCTIONS (For Command Line)
# ============================================================================

async def quick_query(question: str, target: str = "all"):
    """
    Quick query from command line.
    
    Args:
        question: Your research question
        target: "rl", "arxiv", "all", "team", or "compare"
    """
    
    if target == "rl":
        return await query_rl_papers(question)
    elif target == "arxiv":
        return await query_arxiv_papers(question)
    elif target == "all":
        return await query_all_papers(question)
    elif target == "team":
        return await query_with_team(question)
    elif target == "compare":
        return await compare_across_knowledge_bases(question)
    else:
        print(f"❌ Invalid target: {target}")
        print("   Use: 'rl', 'arxiv', 'all', 'team', or 'compare'")
        return None


# ============================================================================
# MAIN EXECUTION
# ============================================================================

async def main():
    """Main function."""
    
    print("🚀 Unified Query System")
    print("="*60)
    print("\n📋 Choose an option:")
    print("   1. Setup system (add papers to knowledge bases)")
    print("   2. Interactive query interface")
    print("   3. Quick query")
    
    choice = input("\n   Enter choice (1-3): ").strip()
    
    if choice == "1":
        await setup_unified_system()
    elif choice == "2":
        await interactive_query()
    elif choice == "3":
        question = input("\n   Enter your question: ").strip()
        if question:
            await quick_query(question, "team")
        else:
            print("❌ No question provided")
    else:
        print("❌ Invalid choice")


if __name__ == "__main__":
    asyncio.run(main())
