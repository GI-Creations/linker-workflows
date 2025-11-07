"""
Research Paper Assistant - Complete System

A comprehensive research assistant that allows you to:
1. Add your own research papers (PDF files)
2. Search and retrieve papers from ArXiv
3. Create multiple custom knowledge bases
4. Query across all knowledge bases
5. Get comparative analysis and literature reviews

Usage:
    python research_paper_assistant.py
"""

import asyncio
import sys
from pathlib import Path
from typing import List, Optional, Dict, Any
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
# GLOBAL CONFIGURATION
# ============================================================================

EMBEDDER_CONFIG = {
    "id": "text-embedding-3-small",
    "dimensions": 1536
}

PDF_READER_CONFIG = {
    "chunk_size": 1500,
    "chunk_overlap": 200,
    "extract_images": True,
    "extract_tables": True
}

# Global database for all agents
GLOBAL_DB = SqliteDb(
    db_file="tmp/research_assistant.db",
    session_table="research_sessions",
    knowledge_table="research_knowledge",
)

# Store all knowledge bases
KNOWLEDGE_BASES: Dict[str, Knowledge] = {}
AGENTS: Dict[str, Agent] = {}

# ============================================================================
# KNOWLEDGE BASE MANAGEMENT
# ============================================================================

def create_knowledge_base(name: str, table_name: str) -> Knowledge:
    """Create a new knowledge base."""
    
    kb = Knowledge(
        vector_db=LanceDb(
            table_name=table_name,
            uri=f"tmp/lancedb/{table_name}",
            search_type=SearchType.hybrid,
            embedder=OpenAIEmbedder(**EMBEDDER_CONFIG),
        ),
    )
    
    KNOWLEDGE_BASES[name] = kb
    return kb


def get_or_create_kb(name: str, table_name: str) -> Knowledge:
    """Get existing knowledge base or create new one."""
    
    if name in KNOWLEDGE_BASES:
        return KNOWLEDGE_BASES[name]
    return create_knowledge_base(name, table_name)


# ============================================================================
# PAPER MANAGEMENT
# ============================================================================

async def add_local_papers(kb_name: str, paper_paths: List[str], metadata: Optional[Dict] = None) -> bool:
    """Add local PDF papers to a knowledge base."""
    
    print(f"\n📄 Adding {len(paper_paths)} papers to '{kb_name}'...")
    
    # Get or create knowledge base
    table_name = kb_name.lower().replace(" ", "_")
    kb = get_or_create_kb(kb_name, table_name)
    
    # Prepare papers
    pdf_reader = PDFReader(**PDF_READER_CONFIG)
    papers_data = []
    
    for paper_path in paper_paths:
        paper_metadata = {
            "source": "local",
            "kb_name": kb_name,
            "filename": Path(paper_path).name,
            **(metadata or {})
        }
        
        papers_data.append({
            "path": paper_path,
            "metadata": paper_metadata,
            "reader": pdf_reader
        })
    
    try:
        await kb.add_contents_async(papers_data)
        print(f"✅ Successfully added {len(papers_data)} papers to '{kb_name}'")
        return True
    except Exception as e:
        print(f"❌ Error adding papers: {e}")
        return False


async def add_arxiv_papers(kb_name: str, topics: List[str], max_results: int = 5) -> bool:
    """Add papers from ArXiv to a knowledge base."""
    
    print(f"\n📥 Retrieving ArXiv papers for '{kb_name}'...")
    
    # Get or create knowledge base
    table_name = kb_name.lower().replace(" ", "_")
    kb = get_or_create_kb(kb_name, table_name)
    
    arxiv_reader = ArxivReader(max_results=max_results)
    
    for topic in topics:
        print(f"   Searching: {topic}")
        try:
            await kb.add_content_async(
                topics=[topic],
                reader=arxiv_reader,
                metadata={
                    "source": "arxiv",
                    "kb_name": kb_name,
                    "topic": topic
                }
            )
            print(f"   ✅ Added papers for: {topic}")
        except Exception as e:
            print(f"   ❌ Error for {topic}: {e}")
    
    return True


async def scan_and_add_local_papers(directory: str = "papers", kb_name: str = "My Papers") -> bool:
    """Scan a directory and add all PDF papers."""
    
    papers_dir = Path(directory)
    if not papers_dir.exists():
        print(f"❌ Directory not found: {directory}")
        return False
    
    pdf_files = list(papers_dir.glob("**/*.pdf"))
    
    if not pdf_files:
        print(f"❌ No PDF files found in {directory}")
        return False
    
    print(f"✅ Found {len(pdf_files)} papers in {directory}")
    for i, pdf in enumerate(pdf_files[:5], 1):
        print(f"   {i}. {pdf.name}")
    if len(pdf_files) > 5:
        print(f"   ... and {len(pdf_files) - 5} more")
    
    paper_paths = [str(p) for p in pdf_files]
    return await add_local_papers(kb_name, paper_paths)


# ============================================================================
# AGENT MANAGEMENT
# ============================================================================

def create_agent(name: str, kb_name: str, role: str, instructions: List[str]) -> Agent:
    """Create an agent for a specific knowledge base."""
    
    if kb_name not in KNOWLEDGE_BASES:
        print(f"❌ Knowledge base '{kb_name}' not found")
        return None
    
    kb = KNOWLEDGE_BASES[kb_name]
    
    agent = Agent(
        name=name,
        role=role,
        model=OpenAIChat(id="gpt-4o"),
        knowledge=kb,
        search_knowledge=True,
        db=GLOBAL_DB,
        instructions=instructions,
        markdown=True,
        add_history_to_context=True,
    )
    
    AGENTS[name] = agent
    return agent


def create_default_agents():
    """Create default agents for existing knowledge bases."""
    
    for kb_name in KNOWLEDGE_BASES.keys():
        agent_name = f"{kb_name} Analyst"
        
        if agent_name not in AGENTS:
            agent = create_agent(
                name=agent_name,
                kb_name=kb_name,
                role=f"Analyze papers from {kb_name}",
                instructions=[
                    f"Analyze papers from the {kb_name} knowledge base.",
                    "Focus on methodologies, findings, and contributions.",
                    "Always cite specific papers when referencing content.",
                    "Provide clear and detailed analysis."
                ]
            )
            if agent:
                print(f"✅ Created agent: {agent_name}")


# ============================================================================
# QUERY SYSTEM
# ============================================================================

async def query_knowledge_base(kb_name: str, question: str) -> Optional[str]:
    """Query a specific knowledge base."""
    
    agent_name = f"{kb_name} Analyst"
    
    if agent_name not in AGENTS:
        print(f"❌ Agent not found for '{kb_name}'")
        return None
    
    agent = AGENTS[agent_name]
    
    try:
        response = await agent.arun(question)
        return response.content
    except Exception as e:
        print(f"❌ Error querying {kb_name}: {e}")
        return None


async def query_all_knowledge_bases(question: str) -> Dict[str, str]:
    """Query all knowledge bases and return results."""
    
    results = {}
    
    for kb_name in KNOWLEDGE_BASES.keys():
        print(f"\n🔍 Querying '{kb_name}'...")
        result = await query_knowledge_base(kb_name, question)
        if result:
            results[kb_name] = result
    
    return results


async def comparative_analysis(question: str) -> Optional[str]:
    """Get comparative analysis across all knowledge bases."""
    
    # Create comparative agent if not exists
    if "Comparative Analyst" not in AGENTS:
        comparative_agent = Agent(
            name="Comparative Analyst",
            role="Compare and synthesize findings across knowledge bases",
            model=OpenAIChat(id="gpt-4o"),
            db=GLOBAL_DB,
            instructions=[
                "Synthesize information from multiple knowledge bases.",
                "Compare methodologies, results, and conclusions.",
                "Identify consensus views and conflicting findings.",
                "Highlight research gaps and opportunities.",
            ],
            markdown=True,
        )
        AGENTS["Comparative Analyst"] = comparative_agent
    
    # Get results from all knowledge bases
    all_results = await query_all_knowledge_bases(question)
    
    if not all_results:
        return "No results found across knowledge bases."
    
    # Create context for comparative agent
    context = f"Question: {question}\n\n"
    for kb_name, result in all_results.items():
        context += f"=== {kb_name} ===\n{result}\n\n"
    
    # Get comparative analysis
    comparative_agent = AGENTS["Comparative Analyst"]
    try:
        response = await comparative_agent.arun(
            f"Provide a comparative analysis based on these findings:\n\n{context}"
        )
        return response.content
    except Exception as e:
        print(f"❌ Error in comparative analysis: {e}")
        return None


# ============================================================================
# INTERACTIVE MENU SYSTEM
# ============================================================================

def show_main_menu():
    """Display main menu."""
    
    print("\n" + "="*60)
    print("🎓 Research Paper Assistant")
    print("="*60)
    print("\n📚 Knowledge Bases:")
    
    if KNOWLEDGE_BASES:
        for i, kb_name in enumerate(KNOWLEDGE_BASES.keys(), 1):
            print(f"   {i}. {kb_name}")
    else:
        print("   (No knowledge bases created yet)")
    
    print("\n📋 Main Menu:")
    print("   1. Add local papers (from folder)")
    print("   2. Add papers from ArXiv")
    print("   3. Create new knowledge base")
    print("   4. Query a knowledge base")
    print("   5. Query all knowledge bases")
    print("   6. Comparative analysis")
    print("   7. List all papers")
    print("   8. Exit")


async def add_local_papers_menu():
    """Menu for adding local papers."""
    
    print("\n📁 Add Local Papers")
    print("-"*60)
    
    directory = input("   Papers directory (default: papers): ").strip() or "papers"
    kb_name = input("   Knowledge base name (default: My Papers): ").strip() or "My Papers"
    
    await scan_and_add_local_papers(directory, kb_name)
    create_default_agents()


async def add_arxiv_papers_menu():
    """Menu for adding ArXiv papers."""
    
    print("\n📥 Add ArXiv Papers")
    print("-"*60)
    
    kb_name = input("   Knowledge base name (default: ArXiv Papers): ").strip() or "ArXiv Papers"
    topics_input = input("   Research topics (comma-separated): ").strip()
    
    if not topics_input:
        print("❌ No topics provided")
        return
    
    topics = [t.strip() for t in topics_input.split(",")]
    max_results = input("   Papers per topic (default: 5): ").strip()
    max_results = int(max_results) if max_results else 5
    
    await add_arxiv_papers(kb_name, topics, max_results)
    create_default_agents()


def create_knowledge_base_menu():
    """Menu for creating a new knowledge base."""
    
    print("\n📚 Create New Knowledge Base")
    print("-"*60)
    
    kb_name = input("   Knowledge base name: ").strip()
    
    if not kb_name:
        print("❌ Name required")
        return
    
    table_name = kb_name.lower().replace(" ", "_")
    create_knowledge_base(kb_name, table_name)
    print(f"✅ Created knowledge base: {kb_name}")


async def query_kb_menu():
    """Menu for querying a specific knowledge base."""
    
    if not KNOWLEDGE_BASES:
        print("❌ No knowledge bases available")
        return
    
    print("\n🔍 Query Knowledge Base")
    print("-"*60)
    print("\nAvailable knowledge bases:")
    
    kb_list = list(KNOWLEDGE_BASES.keys())
    for i, kb_name in enumerate(kb_list, 1):
        print(f"   {i}. {kb_name}")
    
    choice = input("\n   Select knowledge base (number): ").strip()
    
    try:
        kb_name = kb_list[int(choice) - 1]
    except (ValueError, IndexError):
        print("❌ Invalid selection")
        return
    
    question = input("   Your question: ").strip()
    
    if not question:
        print("❌ Question required")
        return
    
    print(f"\n💬 Querying '{kb_name}'...")
    print("-"*60)
    
    result = await query_knowledge_base(kb_name, question)
    
    if result:
        print(f"\n✅ Response:")
        print("="*60)
        print(result)
        print("="*60)


async def query_all_menu():
    """Menu for querying all knowledge bases."""
    
    if not KNOWLEDGE_BASES:
        print("❌ No knowledge bases available")
        return
    
    print("\n🔍 Query All Knowledge Bases")
    print("-"*60)
    
    question = input("   Your question: ").strip()
    
    if not question:
        print("❌ Question required")
        return
    
    print(f"\n💬 Querying all knowledge bases...")
    
    results = await query_all_knowledge_bases(question)
    
    if results:
        print(f"\n✅ Results from {len(results)} knowledge bases:")
        print("="*60)
        
        for kb_name, result in results.items():
            print(f"\n📚 {kb_name}:")
            print("-"*60)
            print(result)
            print()


async def comparative_analysis_menu():
    """Menu for comparative analysis."""
    
    if not KNOWLEDGE_BASES:
        print("❌ No knowledge bases available")
        return
    
    if len(KNOWLEDGE_BASES) < 2:
        print("⚠️  Need at least 2 knowledge bases for comparison")
        return
    
    print("\n🔬 Comparative Analysis")
    print("-"*60)
    
    question = input("   Your question: ").strip()
    
    if not question:
        print("❌ Question required")
        return
    
    print(f"\n💬 Performing comparative analysis...")
    
    result = await comparative_analysis(question)
    
    if result:
        print(f"\n✅ Comparative Analysis:")
        print("="*60)
        print(result)
        print("="*60)


def list_papers_menu():
    """List all papers in all knowledge bases."""
    
    print("\n📄 Papers in Knowledge Bases")
    print("="*60)
    
    for kb_name in KNOWLEDGE_BASES.keys():
        print(f"\n📚 {kb_name}:")
        print("-"*60)
        
        # Try to search for papers
        kb = KNOWLEDGE_BASES[kb_name]
        try:
            results = kb.search(query="research", num_documents=10)
            if results:
                for i, result in enumerate(results, 1):
                    if hasattr(result, 'metadata'):
                        filename = result.metadata.get('filename', 'Unknown')
                        print(f"   {i}. {filename}")
                    else:
                        print(f"   {i}. Paper {i}")
            else:
                print("   (No papers found)")
        except Exception as e:
            print(f"   (Could not list papers: {e})")


# ============================================================================
# COMMAND LINE INTERFACE
# ============================================================================

async def quick_query(kb_name: str, question: str):
    """Quick query from command line."""
    
    print(f"🔍 Quick Query")
    print("="*60)
    print(f"Knowledge Base: {kb_name}")
    print(f"Question: {question}")
    print("="*60)
    
    result = await query_knowledge_base(kb_name, question)
    
    if result:
        print(f"\n✅ Response:")
        print(result)
    else:
        print(f"\n❌ No response")


async def setup_default_system():
    """Set up default system with local papers."""
    
    print("🚀 Setting Up Research Paper Assistant")
    print("="*60)
    
    # Check for papers directory
    papers_dir = Path("papers")
    if papers_dir.exists():
        pdf_files = list(papers_dir.glob("**/*.pdf"))
        if pdf_files:
            print(f"\n✅ Found {len(pdf_files)} papers in papers/")
            
            # Add to default knowledge base
            await scan_and_add_local_papers("papers", "My Research Papers")
            create_default_agents()
            
            print("\n✅ Default system ready!")
            return True
    
    print("\n⚠️  No papers found in papers/ directory")
    print("💡 Add PDF files to papers/ or use the menu to add papers")
    return False


# ============================================================================
# MAIN FUNCTION
# ============================================================================

async def main():
    """Main function."""
    
    print("\n🎓 Research Paper Assistant")
    print("="*60)
    
    # Check command line arguments
    if len(sys.argv) > 1:
        command = sys.argv[1]
        
        if command == "setup":
            # Quick setup
            await setup_default_system()
            return
        
        elif command == "query" and len(sys.argv) >= 4:
            # Quick query: python research_paper_assistant.py query "KB Name" "Question"
            kb_name = sys.argv[2]
            question = sys.argv[3]
            await quick_query(kb_name, question)
            return
        
        elif command == "help":
            print("\nUsage:")
            print("   python research_paper_assistant.py              # Interactive mode")
            print("   python research_paper_assistant.py setup        # Quick setup")
            print("   python research_paper_assistant.py query \"KB\" \"Question\"")
            return
    
    # Try to set up default system
    await setup_default_system()
    
    # Interactive menu
    while True:
        show_main_menu()
        
        choice = input("\n   Select option (1-8): ").strip()
        
        if choice == "1":
            await add_local_papers_menu()
        elif choice == "2":
            await add_arxiv_papers_menu()
        elif choice == "3":
            create_knowledge_base_menu()
        elif choice == "4":
            await query_kb_menu()
        elif choice == "5":
            await query_all_menu()
        elif choice == "6":
            await comparative_analysis_menu()
        elif choice == "7":
            list_papers_menu()
        elif choice == "8":
            print("\n👋 Goodbye!")
            break
        else:
            print("❌ Invalid choice")


if __name__ == "__main__":
    asyncio.run(main())
