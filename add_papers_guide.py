"""
Complete Guide: Adding Research Papers and Creating Knowledge Bases

This guide shows you how to:
1. Add research papers to your system
2. Create custom knowledge bases with names and descriptions
3. Organize papers by research area, project, or topic
"""

import asyncio
import os
from pathlib import Path
from typing import List, Dict, Any
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

from agno.knowledge import Knowledge
from agno.knowledge.embedder.openai import OpenAIEmbedder
from agno.knowledge.reader.pdf_reader import PDFReader
from agno.vectordb.lancedb import LanceDb, SearchType
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.db.sqlite import SqliteDb

# ============================================================================
# METHOD 1: Create Custom Knowledge Base with Your Papers
# ============================================================================

def create_custom_knowledge_base(
    kb_name: str,
    kb_description: str,
    table_name: str,
    research_area: str = "general"
) -> Knowledge:
    """
    Create a custom knowledge base with name and description.
    
    Args:
        kb_name: Display name for the knowledge base
        kb_description: Description of what this KB contains
        table_name: Unique table name for vector database
        research_area: Research area for categorization
    
    Returns:
        Configured Knowledge base object
    """
    
    print(f"📁 Creating knowledge base: {kb_name}")
    print(f"📝 Description: {kb_description}")
    print(f"🔬 Research Area: {research_area}")
    print(f"💾 Table: {table_name}")
    
    # Create the knowledge base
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
    
    print(f"✅ Knowledge base '{kb_name}' created successfully!")
    return kb

# ============================================================================
# METHOD 2: Add Papers to Knowledge Base
# ============================================================================

async def add_papers_to_knowledge_base(
    kb: Knowledge,
    paper_paths: List[str],
    metadata: Dict[str, Any] = None
):
    """
    Add research papers to a knowledge base with metadata.
    
    Args:
        kb: Knowledge base object
        paper_paths: List of paths to PDF files
        metadata: Additional metadata for all papers
    """
    
    # Custom PDF reader for research papers
    research_reader = PDFReader(
        chunk_size=1500,  # Larger chunks for academic context
        chunk_overlap=200,  # Maintain context
        extract_images=True,  # Extract figures
        extract_tables=True   # Extract data tables
    )
    
    papers_data = []
    
    for paper_path in paper_paths:
        # Check if file exists
        if not Path(paper_path).exists():
            print(f"⚠️  File not found: {paper_path}")
            continue
        
        # Default metadata
        paper_metadata = {
            "source": "user_upload",
            "kb_name": kb.metadata.get("name", "Custom KB"),
            "kb_description": kb.metadata.get("description", "Custom knowledge base"),
            "document_type": "research_paper",
            "upload_date": "2024-01-15",
            **(metadata or {})
        }
        
        papers_data.append({
            "path": paper_path,
            "metadata": paper_metadata,
            "reader": research_reader
        })
        
        print(f"📄 Added: {Path(paper_path).name}")
    
    if papers_data:
        print(f"\n📚 Processing {len(papers_data)} papers...")
        await kb.add_contents_async(papers_data)
        print(f"✅ Successfully added {len(papers_data)} papers to knowledge base!")
    else:
        print("❌ No valid papers to add")

# ============================================================================
# METHOD 3: Create Specialized Agent for Your Knowledge Base
# ============================================================================

def create_specialized_agent(
    kb: Knowledge,
    agent_name: str,
    agent_role: str,
    instructions: List[str]
) -> Agent:
    """
    Create a specialized agent for your knowledge base.
    
    Args:
        kb: Knowledge base to use
        agent_name: Name for the agent
        agent_role: Role description
        instructions: List of instructions for the agent
    
    Returns:
        Configured Agent object
    """
    
    # Database for the agent
    db = SqliteDb(
        db_file=f"tmp/{kb.metadata.get('table_name', 'agent')}.db",
        session_table="research_sessions",
        knowledge_table="research_knowledge",
    )
    
    agent = Agent(
        name=agent_name,
        role=agent_role,
        model=OpenAIChat(id="gpt-4o"),
        knowledge=kb,
        search_knowledge=True,
        db=db,
        instructions=instructions,
        markdown=True,
        add_name_to_context=True,
    )
    
    print(f"🤖 Agent '{agent_name}' created for knowledge base!")
    return agent

# ============================================================================
# EXAMPLE 1: Machine Learning Knowledge Base
# ============================================================================

async def create_ml_knowledge_base():
    """Example: Create a Machine Learning knowledge base."""
    
    print("\n" + "="*60)
    print("🧠 Example 1: Machine Learning Knowledge Base")
    print("="*60)
    
    # Create custom knowledge base
    ml_kb = create_custom_knowledge_base(
        kb_name="Machine Learning Research",
        kb_description="Collection of machine learning papers, algorithms, and methodologies",
        table_name="ml_research_papers",
        research_area="machine_learning"
    )
    
    # Example papers (replace with your actual files)
    ml_papers = [
        "papers/ml_paper1.pdf",
        "papers/deep_learning_survey.pdf", 
        "papers/neural_networks_2024.pdf"
    ]
    
    # Add papers with ML-specific metadata
    await add_papers_to_knowledge_base(
        kb=ml_kb,
        paper_paths=ml_papers,
        metadata={
            "research_area": "machine_learning",
            "year": "2024",
            "conference": "NeurIPS",
            "keywords": ["deep learning", "neural networks", "optimization"]
        }
    )
    
    # Create specialized ML agent
    ml_agent = create_specialized_agent(
        kb=ml_kb,
        agent_name="ML Research Analyst",
        agent_role="Analyze machine learning papers and algorithms",
        instructions=[
            "You are an expert in machine learning research.",
            "Focus on methodologies, experimental results, and algorithm innovations.",
            "Always cite specific papers and authors when referencing content.",
            "Identify key contributions and limitations of each approach.",
            "Compare different ML techniques and their applications."
        ]
    )
    
    return ml_kb, ml_agent

# ============================================================================
# EXAMPLE 2: Medical Research Knowledge Base
# ============================================================================

async def create_medical_knowledge_base():
    """Example: Create a Medical Research knowledge base."""
    
    print("\n" + "="*60)
    print("🏥 Example 2: Medical Research Knowledge Base")
    print("="*60)
    
    # Create custom knowledge base
    medical_kb = create_custom_knowledge_base(
        kb_name="Medical Research Papers",
        kb_description="Clinical studies, medical research, and healthcare innovations",
        table_name="medical_research_papers",
        research_area="medical_research"
    )
    
    # Example papers
    medical_papers = [
        "papers/clinical_trial_results.pdf",
        "papers/drug_discovery_2024.pdf",
        "papers/medical_ai_applications.pdf"
    ]
    
    # Add papers with medical-specific metadata
    await add_papers_to_knowledge_base(
        kb=medical_kb,
        paper_paths=medical_papers,
        metadata={
            "research_area": "medical_research",
            "year": "2024",
            "journal": "Nature Medicine",
            "keywords": ["clinical trials", "drug discovery", "medical AI"],
            "peer_reviewed": True
        }
    )
    
    # Create specialized medical agent
    medical_agent = create_specialized_agent(
        kb=medical_kb,
        agent_name="Medical Research Analyst",
        agent_role="Analyze medical research papers and clinical studies",
        instructions=[
            "You are an expert in medical research and clinical studies.",
            "Focus on methodologies, patient outcomes, and statistical significance.",
            "Always cite specific studies and medical journals.",
            "Identify clinical implications and potential applications.",
            "Discuss limitations and ethical considerations in medical research."
        ]
    )
    
    return medical_kb, medical_agent

# ============================================================================
# EXAMPLE 3: Your Personal Research Knowledge Base
# ============================================================================

async def create_personal_knowledge_base():
    """Example: Create your personal research knowledge base."""
    
    print("\n" + "="*60)
    print("👤 Example 3: Your Personal Research Knowledge Base")
    print("="*60)
    
    # Create custom knowledge base
    personal_kb = create_custom_knowledge_base(
        kb_name="My Research Papers",
        kb_description="Personal collection of my published and draft papers",
        table_name="personal_research_papers",
        research_area="personal_research"
    )
    
    # Your papers
    personal_papers = [
        "my_research/my_first_paper.pdf",
        "my_research/conference_proceedings.pdf",
        "my_research/draft_papers/work_in_progress.pdf"
    ]
    
    # Add papers with personal metadata
    await add_papers_to_knowledge_base(
        kb=personal_kb,
        paper_paths=personal_papers,
        metadata={
            "research_area": "personal_research",
            "author": "Your Name",
            "institution": "Your University",
            "keywords": ["your", "research", "areas"],
            "personal_collection": True
        }
    )
    
    # Create specialized personal agent
    personal_agent = create_specialized_agent(
        kb=personal_kb,
        agent_name="Personal Research Analyst",
        agent_role="Analyze my personal research papers and drafts",
        instructions=[
            "You are analyzing my personal research papers.",
            "Focus on my methodologies, findings, and contributions.",
            "Identify patterns and themes across my work.",
            "Suggest improvements and future research directions.",
            "Help me understand the impact and novelty of my research."
        ]
    )
    
    return personal_kb, personal_agent

# ============================================================================
# UTILITY FUNCTIONS
# ============================================================================

def list_available_papers(directory: str = "papers") -> List[str]:
    """List all PDF files in a directory."""
    
    papers_dir = Path(directory)
    if not papers_dir.exists():
        print(f"❌ Directory '{directory}' does not exist")
        return []
    
    pdf_files = list(papers_dir.glob("**/*.pdf"))
    paper_paths = [str(pdf) for pdf in pdf_files]
    
    print(f"\n📁 Found {len(paper_paths)} PDF files in '{directory}':")
    for i, paper in enumerate(paper_paths, 1):
        print(f"   {i}. {Path(paper).name}")
    
    return paper_paths

def create_knowledge_base_from_directory(
    directory: str,
    kb_name: str,
    kb_description: str,
    table_name: str,
    metadata: Dict[str, Any] = None
) -> Knowledge:
    """Create a knowledge base from all PDFs in a directory."""
    
    print(f"\n📚 Creating knowledge base from directory: {directory}")
    
    # Get all papers in directory
    paper_paths = list_available_papers(directory)
    
    if not paper_paths:
        print("❌ No PDF files found in directory")
        return None
    
    # Create knowledge base
    kb = create_custom_knowledge_base(
        kb_name=kb_name,
        kb_description=kb_description,
        table_name=table_name
    )
    
    # Add all papers
    asyncio.run(add_papers_to_knowledge_base(kb, paper_paths, metadata))
    
    return kb

# ============================================================================
# MAIN EXECUTION
# ============================================================================

async def main():
    """Main function demonstrating all methods."""
    
    print("🚀 Complete Guide: Adding Research Papers and Knowledge Bases")
    print("="*60)
    
    # First, show available papers
    print("\n📋 Available Papers:")
    list_available_papers("papers")
    list_available_papers("my_research")
    
    # Example 1: ML Knowledge Base
    try:
        ml_kb, ml_agent = await create_ml_knowledge_base()
        
        # Test the agent
        print("\n🔍 Testing ML Agent:")
        response = await ml_agent.arun(
            "Summarize the main methodologies in my machine learning papers"
        )
        print(response.content[:500] + "...")
        
    except Exception as e:
        print(f"⚠️  ML example failed (no papers found): {e}")
    
    # Example 2: Medical Knowledge Base
    try:
        medical_kb, medical_agent = await create_medical_knowledge_base()
    except Exception as e:
        print(f"⚠️  Medical example failed (no papers found): {e}")
    
    # Example 3: Personal Knowledge Base
    try:
        personal_kb, personal_agent = await create_personal_knowledge_base()
    except Exception as e:
        print(f"⚠️  Personal example failed (no papers found): {e}")
    
    print("\n" + "="*60)
    print("✅ Guide completed! Now you can:")
    print("   1. Add your PDF papers to papers/ or my_research/ directories")
    print("   2. Create custom knowledge bases with names and descriptions")
    print("   3. Create specialized agents for each knowledge base")
    print("   4. Query your papers with natural language")

if __name__ == "__main__":
    asyncio.run(main())
