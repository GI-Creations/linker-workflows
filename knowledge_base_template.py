"""
Knowledge Base Template

Copy and modify this template to create your own custom knowledge bases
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

# ============================================================================
# TEMPLATE: Create Your Custom Knowledge Base
# ============================================================================

async def create_your_knowledge_base():
    """
    TEMPLATE: Modify this function to create your custom knowledge base
    
    Steps:
    1. Update CONFIGURATION section
    2. Add your PDF papers to the specified directory
    3. Run this script
    """
    
    # ========================================================================
    # STEP 1: CONFIGURE YOUR KNOWLEDGE BASE
    # ========================================================================
    
    # Basic Information
    KB_NAME = "Your Research Name"           # e.g., "Computer Vision Research"
    KB_DESCRIPTION = "Your description"     # e.g., "Collection of computer vision papers on object detection"
    RESEARCH_AREA = "your_research_area"     # e.g., "computer_vision"
    TABLE_NAME = "your_table_name"           # e.g., "computer_vision_papers"
    
    # Paper Directory (where your PDFs are stored)
    PAPERS_DIRECTORY = "your_papers"         # e.g., "papers/computer_vision"
    
    # Metadata for all papers
    COMMON_METADATA = {
        "research_area": RESEARCH_AREA,
        "year": "2024",
        "keywords": ["your", "keywords"],
        "institution": "Your Institution",
        "status": "published"
    }
    
    # Agent Instructions
    AGENT_INSTRUCTIONS = [
        f"You are an expert in {RESEARCH_AREA} research.",
        f"Analyze papers from the {KB_NAME} knowledge base.",
        "Focus on methodologies, experimental results, and innovations.",
        "Always cite specific papers and authors when referencing content.",
        "Identify key contributions and limitations of each approach.",
        "Compare different techniques and their applications."
    ]
    
    # ========================================================================
    # STEP 2: CREATE KNOWLEDGE BASE (No changes needed below)
    # ========================================================================
    
    print(f"🚀 Creating Knowledge Base: {KB_NAME}")
    print("="*60)
    
    # Check if papers directory exists
    papers_path = Path(PAPERS_DIRECTORY)
    if not papers_path.exists():
        print(f"❌ Directory '{PAPERS_DIRECTORY}' does not exist!")
        print(f"💡 Please create it and add your PDF papers: mkdir {PAPERS_DIRECTORY}")
        return None, None
    
    # Find all PDF files
    pdf_files = list(papers_path.glob("**/*.pdf"))
    if not pdf_files:
        print(f"❌ No PDF files found in '{PAPERS_DIRECTORY}'!")
        print(f"💡 Please add your PDF papers to the directory")
        return None, None
    
    print(f"📁 Found {len(pdf_files)} papers in '{PAPERS_DIRECTORY}':")
    for i, pdf in enumerate(pdf_files[:10], 1):
        print(f"   {i}. {pdf.name}")
    if len(pdf_files) > 10:
        print(f"   ... and {len(pdf_files) - 10} more papers")
    
    # Create knowledge base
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
    
    # Add papers
    print(f"\n📚 Adding papers to knowledge base...")
    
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
                "upload_date": "2024-01-15",
                **COMMON_METADATA
            },
            "reader": research_reader
        })
    
    try:
        await kb.add_contents_async(papers_data)
        print(f"✅ Successfully added {len(papers_data)} papers!")
    except Exception as e:
        print(f"❌ Error adding papers: {e}")
        return None, None
    
    # Create specialized agent
    agent = Agent(
        name=f"{KB_NAME} Analyst",
        role=f"Analyze papers from {KB_NAME}",
        model=OpenAIChat(id="gpt-4o"),
        knowledge=kb,
        search_knowledge=True,
        instructions=AGENT_INSTRUCTIONS,
        markdown=True,
    )
    
    print(f"✅ Agent created: {agent.name}")
    
    # Test the agent
    print(f"\n🔍 Testing your knowledge base...")
    test_queries = [
        f"What are the main research topics in my {RESEARCH_AREA} papers?",
        f"Summarize the key methodologies used in these papers",
        f"What are the most recent findings and innovations?"
    ]
    
    for i, query in enumerate(test_queries[:2], 1):  # Test first 2 queries
        print(f"\n📝 Test Query {i}: {query}")
        try:
            response = await agent.arun(query)
            print(f"📊 Response: {response.content[:300]}...")
        except Exception as e:
            print(f"❌ Error: {e}")
    
    # Summary
    print(f"\n" + "="*60)
    print(f"✅ Knowledge Base '{KB_NAME}' Created Successfully!")
    print("="*60)
    print(f"📊 Configuration:")
    print(f"   • Name: {KB_NAME}")
    print(f"   • Description: {KB_DESCRIPTION}")
    print(f"   • Research Area: {RESEARCH_AREA}")
    print(f"   • Papers: {len(pdf_files)}")
    print(f"   • Table: {TABLE_NAME}")
    print(f"   • Directory: {PAPERS_DIRECTORY}")
    
    print(f"\n💾 Files Created:")
    print(f"   • Vector DB: tmp/lancedb/{TABLE_NAME}/")
    print(f"   • Agent: {agent.name}")
    
    print(f"\n🔧 Usage:")
    print(f"   # Query your papers:")
    print(f"   response = await agent.arun('Your question here')")
    
    return kb, agent

# ============================================================================
# EXAMPLES: Pre-configured Knowledge Bases
# ============================================================================

async def create_nlp_knowledge_base():
    """Example: Natural Language Processing Knowledge Base"""
    
    KB_NAME = "NLP Research Papers"
    KB_DESCRIPTION = "Collection of natural language processing papers on transformers and language models"
    RESEARCH_AREA = "natural_language_processing"
    TABLE_NAME = "nlp_research_papers"
    PAPERS_DIRECTORY = "papers/nlp"
    
    COMMON_METADATA = {
        "research_area": RESEARCH_AREA,
        "year": "2024",
        "keywords": ["nlp", "transformers", "language_models", "bert", "gpt"],
        "conference": "ACL, EMNLP, NAACL"
    }
    
    AGENT_INSTRUCTIONS = [
        "You are an expert in natural language processing research.",
        "Focus on transformer architectures, language models, and NLP methodologies.",
        "Analyze experimental results and model performance.",
        "Compare different approaches and their applications.",
        "Identify trends and future directions in NLP."
    ]
    
    # Implementation would go here...
    # (Copy from template above)
    
async def create_computer_vision_knowledge_base():
    """Example: Computer Vision Knowledge Base"""
    
    KB_NAME = "Computer Vision Research"
    KB_DESCRIPTION = "Collection of computer vision papers on object detection and image recognition"
    RESEARCH_AREA = "computer_vision"
    TABLE_NAME = "computer_vision_papers"
    PAPERS_DIRECTORY = "papers/computer_vision"
    
    COMMON_METADATA = {
        "research_area": RESEARCH_AREA,
        "year": "2024",
        "keywords": ["computer_vision", "object_detection", "cnn", "yolo", "image_recognition"],
        "conference": "CVPR, ICCV, ECCV"
    }
    
    AGENT_INSTRUCTIONS = [
        "You are an expert in computer vision research.",
        "Focus on object detection, image recognition, and CNN architectures.",
        "Analyze experimental results and model accuracy.",
        "Compare different vision architectures and their applications.",
        "Identify trends and future directions in computer vision."
    ]
    
    # Implementation would go here...
    # (Copy from template above)

# ============================================================================
# MAIN EXECUTION
# ============================================================================

if __name__ == "__main__":
    print("🚀 Knowledge Base Template")
    print("="*60)
    print("Choose an option:")
    print("1. Create your custom knowledge base (template)")
    print("2. Create NLP knowledge base (example)")
    print("3. Create Computer Vision knowledge base (example)")
    
    choice = input("\nEnter choice (1-3): ").strip()
    
    if choice == "1":
        asyncio.run(create_your_knowledge_base())
    elif choice == "2":
        asyncio.run(create_nlp_knowledge_base())
    elif choice == "3":
        asyncio.run(create_computer_vision_knowledge_base())
    else:
        print("Invalid choice. Please run again and select 1, 2, or 3.")
