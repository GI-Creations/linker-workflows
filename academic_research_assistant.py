"""
Academic Research Assistant - Multi-Knowledge Base System

This system provides:
1. Private Papers Library - For users to upload their own research papers
2. ArXiv Academic Database - For searching and analyzing public preprints
3. Specialized agents for different analysis tasks
4. Team coordination for comprehensive research insights
"""

import asyncio
import os
from pathlib import Path
from dotenv import load_dotenv
from agno.agent import Agent
from agno.knowledge import Knowledge
from agno.knowledge.embedder.openai import OpenAIEmbedder
from agno.knowledge.reader.pdf_reader import PDFReader
from agno.knowledge.reader.arxiv_reader import ArxivReader
from agno.models.openai import OpenAIChat
from agno.team import Team
from agno.vectordb.lancedb import LanceDb, SearchType
from agno.vectordb.pgvector import PgVector
from agno.os import AgentOS
from agno.db.sqlite import SqliteDb

# Load environment variables
load_dotenv()

# ============================================================================
# KNOWLEDGE BASE 1: Private Papers Library (User Uploaded Papers)
# ============================================================================

private_papers_kb = Knowledge(
    vector_db=LanceDb(
        table_name="private_research_papers",
        uri="tmp/lancedb/private_papers",
        search_type=SearchType.hybrid,
        embedder=OpenAIEmbedder(
            id="text-embedding-3-small",
            dimensions=1536
        ),
    ),
)

# Custom PDF reader for research papers with appropriate chunking
research_paper_reader = PDFReader(
    chunk_size=1500,  # Larger chunks for academic context
    chunk_overlap=200,  # Overlap to maintain context
)

# ============================================================================
# KNOWLEDGE BASE 2: ArXiv Academic Database (Public Preprints)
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
# HELPER FUNCTIONS FOR DOCUMENT INGESTION
# ============================================================================

async def upload_private_papers(paper_paths: list, metadata: dict = None):
    """
    Upload user's private research papers to the private knowledge base.
    
    Args:
        paper_paths: List of paths to PDF files
        metadata: Optional metadata for all papers
    """
    papers_data = []
    
    for paper_path in paper_paths:
        paper_metadata = {
            "source": "private_library",
            "kb_name": "Private Research Papers",
            "kb_description": "User's personal collection of research papers",
            "document_type": "research_paper",
            **(metadata or {})
        }
        
        papers_data.append({
            "path": paper_path,
            "metadata": paper_metadata,
            "reader": research_paper_reader
        })
    
    # Upload all papers
    await private_papers_kb.add_contents_async(papers_data)
    print(f"✅ Uploaded {len(paper_paths)} papers to Private Papers Library")


async def ingest_arxiv_papers(topics: list, max_results: int = 10):
    """
    Search and ingest papers from ArXiv on specific topics.
    
    Args:
        topics: List of research topics to search
        max_results: Maximum papers per topic
    """
    arxiv_reader = ArxivReader(max_results=max_results)
    
    for topic in topics:
        await arxiv_papers_kb.add_content_async(
            topics=[topic],
            reader=arxiv_reader,
            metadata={
                "source": "arxiv",
                "kb_name": "ArXiv Academic Database",
                "kb_description": "Public preprint repository for recent research",
                "document_type": "preprint",
                "topic": topic
            }
        )
        print(f"✅ Ingested ArXiv papers for topic: {topic}")


# ============================================================================
# SPECIALIZED AGENTS FOR RESEARCH ANALYSIS
# ============================================================================

# Database for session management (defined early for use in agents)
db = SqliteDb(
    db_file="tmp/research_assistant.db",
    session_table="research_sessions",
    knowledge_table="research_knowledge",
)

# Agent 1: Private Papers Analyzer
private_papers_analyst = Agent(
    name="Private Papers Analyst",
    role="Analyze user's private research paper collection",
    model=OpenAIChat(id="gpt-4o"),
    knowledge=private_papers_kb,
    search_knowledge=True,
    db=db,
    instructions=[
        "You analyze papers from the user's private research collection.",
        "Focus on methodologies, findings, and contributions in uploaded papers.",
        "Always cite specific papers and page numbers when referencing content.",
        "Identify patterns and themes across multiple papers.",
        "Note any limitations or gaps mentioned in the papers.",
    ],
    markdown=True,
    add_name_to_context=True,
)

# Agent 2: ArXiv Papers Researcher
arxiv_researcher = Agent(
    name="ArXiv Researcher",
    role="Search and analyze recent papers from ArXiv",
    model=OpenAIChat(id="gpt-4o"),
    knowledge=arxiv_papers_kb,
    search_knowledge=True,
    db=db,
    instructions=[
        "You search and analyze recent preprints from ArXiv.",
        "Focus on state-of-the-art methods and emerging trends.",
        "Identify recent advances and novel approaches.",
        "Compare and contrast different methodological approaches.",
        "Highlight papers with high citation potential.",
        "Always include ArXiv IDs when referencing papers.",
    ],
    markdown=True,
    add_name_to_context=True,
)

# Agent 3: Comparative Analysis Specialist
comparative_analyst = Agent(
    name="Comparative Analyst",
    role="Compare and synthesize findings across both knowledge bases",
    model=OpenAIChat(id="gpt-4o"),
    db=db,
    instructions=[
        "You synthesize information from both private papers and ArXiv research.",
        "Compare methodologies, results, and conclusions across sources.",
        "Identify consensus views and conflicting findings.",
        "Highlight research gaps and opportunities.",
        "Provide balanced analysis considering recency and citation patterns.",
    ],
    markdown=True,
    add_name_to_context=True,
)

# Agent 4: Literature Review Generator
literature_review_writer = Agent(
    name="Literature Review Writer",
    role="Generate comprehensive literature reviews",
    model=OpenAIChat(id="gpt-4o"),
    db=db,
    instructions=[
        "You create well-structured literature reviews from research analysis.",
        "Organize findings thematically or chronologically as appropriate.",
        "Include proper academic citations and references.",
        "Identify research trends, gaps, and future directions.",
        "Write in formal academic style suitable for publications.",
        "Structure reviews with clear sections and transitions.",
    ],
    markdown=True,
    add_name_to_context=True,
)

# ============================================================================
# RESEARCH TEAM - COLLABORATIVE ANALYSIS
# ============================================================================

research_team = Team(
    name="Academic Research Team",
    model=OpenAIChat(id="gpt-4o"),
    members=[
        private_papers_analyst,
        arxiv_researcher,
        comparative_analyst,
        literature_review_writer,
    ],
    instructions=[
        "You coordinate a team of research specialists.",
        "For any research query:",
        "1. First consult Private Papers Analyst for user's paper insights",
        "2. Then consult ArXiv Researcher for recent academic developments",
        "3. Use Comparative Analyst to synthesize findings from both sources",
        "4. Finally, use Literature Review Writer to produce formal output",
        "Always provide comprehensive analysis with proper citations.",
        "Identify research gaps and suggest future directions.",
    ],
    show_members_responses=True,
    markdown=True,
    delegate_task_to_all_members=False,  # Sequential delegation for structured analysis
)

# ============================================================================
# AGENTOS SETUP FOR WEB INTERFACE
# ============================================================================

# Initialize AgentOS with both knowledge bases and research team
agent_os = AgentOS(
    name="Academic Research Assistant",
    description="Multi-knowledge base research analysis system",
    agents=[
        private_papers_analyst,
        arxiv_researcher,
        comparative_analyst,
        literature_review_writer,
    ],
    teams=[research_team],
    knowledge=[private_papers_kb, arxiv_papers_kb],
)

# ============================================================================
# EXAMPLE USAGE FUNCTIONS
# ============================================================================

async def setup_research_system():
    """Initialize the research system with sample data."""
    
    # Example 1: Upload private papers
    private_paper_paths = [
        "papers/neural_networks_2023.pdf",
        "papers/transformer_architectures.pdf",
        "papers/attention_mechanisms.pdf",
    ]
    
    await upload_private_papers(
        paper_paths=private_paper_paths,
        metadata={
            "research_area": "deep_learning",
            "year": "2023",
            "status": "reviewed"
        }
    )
    
    # Example 2: Ingest ArXiv papers on related topics
    research_topics = [
        "Transformer architectures",
        "Attention mechanisms in neural networks",
        "Large language models",
    ]
    
    await ingest_arxiv_papers(
        topics=research_topics,
        max_results=15
    )


async def query_private_papers(query: str):
    """Query only the private papers knowledge base."""
    response = await private_papers_analyst.arun(query)
    print(f"\n📚 Private Papers Analysis:\n{response.content}")
    return response


async def query_arxiv_papers(query: str):
    """Query only the ArXiv knowledge base."""
    response = await arxiv_researcher.arun(query)
    print(f"\n🔬 ArXiv Research:\n{response.content}")
    return response


async def comprehensive_research_query(query: str):
    """Use the full research team for comprehensive analysis."""
    response = await research_team.arun(query)
    print(f"\n🎓 Comprehensive Research Analysis:\n{response.content}")
    return response


# ============================================================================
# ADVANCED FEATURES: FILTERED SEARCHES
# ============================================================================

async def search_by_research_area(area: str, query: str):
    """Search papers filtered by research area."""
    
    # Search private papers by area
    private_results = await private_papers_kb.asearch(
        query=query,
        max_results=5,
        filters={
            "research_area": area,
            "source": "private_library"
        }
    )
    
    # Search ArXiv papers by topic
    arxiv_results = await arxiv_papers_kb.asearch(
        query=query,
        max_results=5,
        filters={
            "topic": area,
            "source": "arxiv"
        }
    )
    
    return private_results, arxiv_results


async def compare_methodologies(methodology_query: str):
    """Compare methodologies across both knowledge bases."""
    
    # Create a specialized comparison agent
    comparison_agent = Agent(
        name="Methodology Comparator",
        model=OpenAIChat(id="gpt-4o"),
        knowledge=private_papers_kb,  # Can switch or use both
        search_knowledge=True,
        knowledge_filters={"document_type": "research_paper"},
        instructions=[
            "Compare methodologies across different papers.",
            "Highlight advantages and limitations of each approach.",
            "Provide quantitative comparisons where available.",
        ],
        markdown=True,
    )
    
    response = await comparison_agent.arun(methodology_query)
    return response


# ============================================================================
# MAIN EXECUTION
# ============================================================================

async def main():
    """Main execution function with example queries."""
    
    print("🚀 Setting up Academic Research Assistant...")
    
    # Setup the system (only need to run once)
    await setup_research_system()
    
    print("\n" + "="*80)
    print("📊 Example Research Queries")
    print("="*80)
    
    # Example 1: Query private papers only
    await query_private_papers(
        "What are the main findings about attention mechanisms in my papers?"
    )
    
    # Example 2: Query ArXiv papers only
    await query_arxiv_papers(
        "What are the latest developments in transformer architectures?"
    )
    
    # Example 3: Comprehensive analysis using both knowledge bases
    await comprehensive_research_query(
        "Generate a literature review on attention mechanisms in neural networks, "
        "comparing my research with recent ArXiv papers. Identify research gaps."
    )
    
    # Example 4: Filtered search by research area
    private_results, arxiv_results = await search_by_research_area(
        area="deep_learning",
        query="optimization techniques"
    )
    print(f"\n🔍 Found {len(private_results)} private papers and {len(arxiv_results)} ArXiv papers")
    
    # Example 5: Methodology comparison
    methodology_comparison = await compare_methodologies(
        "Compare the training methodologies used for large language models"
    )
    print(f"\n⚖️ Methodology Comparison:\n{methodology_comparison.content}")


def serve_web_interface():
    """Launch the AgentOS web interface."""
    app = agent_os.get_app()
    agent_os.serve(app="research_assistant:app", reload=True, port=8000)


if __name__ == "__main__":
    # Option 1: Run async queries
    asyncio.run(main())
    
    # Option 2: Launch web interface (uncomment to use)
    # serve_web_interface()
