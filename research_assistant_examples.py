"""
Academic Research Assistant - Usage Examples

This file demonstrates how to use the Academic Research Assistant system
for various research tasks and workflows.
"""

import asyncio
from academic_research_assistant import (
    private_papers_kb, arxiv_papers_kb,
    private_papers_analyst, arxiv_researcher,
    comparative_analyst, literature_review_writer,
    research_team, research_paper_reader,
    upload_private_papers, ingest_arxiv_papers,
    query_private_papers, query_arxiv_papers,
    comprehensive_research_query, search_by_research_area,
    compare_methodologies
)
from agno.knowledge.reader.arxiv_reader import ArxivReader

# ============================================================================
# EXAMPLE 1: UPLOAD YOUR PRIVATE PAPERS
# ============================================================================

async def example_upload_private_papers():
    """Example of uploading private research papers."""
    
    print("📚 Example 1: Uploading Private Papers")
    print("="*50)
    
    # Method 1: Upload individual paper with detailed metadata
    await private_papers_kb.add_content_async(
        path="my_research/paper1.pdf",
        reader=research_paper_reader,
        metadata={
            "source": "private_library",
            "author": "Your Name",
            "year": 2024,
            "research_area": "machine_learning",
            "conference": "NeurIPS",
            "status": "published",
            "keywords": ["transformers", "attention", "nlp"]
        }
    )
    
    # Method 2: Bulk upload with common metadata
    papers = [
        {
            "path": "papers/transformer_paper.pdf", 
            "metadata": {"year": 2023, "research_area": "deep_learning"}
        },
        {
            "path": "papers/attention_mechanisms.pdf", 
            "metadata": {"year": 2024, "research_area": "nlp"}
        },
        {
            "path": "papers/vision_transformers.pdf", 
            "metadata": {"year": 2023, "research_area": "computer_vision"}
        }
    ]
    
    await upload_private_papers(
        paper_paths=[p["path"] for p in papers],
        metadata={
            "source": "private_library",
            "kb_name": "Private Research Papers",
            "kb_description": "User's personal collection of research papers",
            "document_type": "research_paper"
        }
    )
    
    print("✅ Private papers uploaded successfully!")

# ============================================================================
# EXAMPLE 2: INGEST ARXIV PAPERS
# ============================================================================

async def example_ingest_arxiv_papers():
    """Example of ingesting papers from ArXiv."""
    
    print("\n🔬 Example 2: Ingesting ArXiv Papers")
    print("="*50)
    
    # Method 1: By specific topics
    await arxiv_papers_kb.add_content_async(
        topics=["Deep Learning", "Computer Vision", "Natural Language Processing"],
        reader=ArxivReader(max_results=20),
        metadata={
            "source": "arxiv",
            "ingestion_date": "2024-01-15",
            "kb_name": "ArXiv Academic Database",
            "kb_description": "Public preprint repository for recent research"
        }
    )
    
    # Method 2: Using the helper function
    research_topics = [
        "Transformer architectures",
        "Attention mechanisms in neural networks",
        "Large language models",
        "Vision transformers",
        "Graph neural networks"
    ]
    
    await ingest_arxiv_papers(
        topics=research_topics,
        max_results=15
    )
    
    print("✅ ArXiv papers ingested successfully!")

# ============================================================================
# EXAMPLE 3: QUERY SPECIFIC KNOWLEDGE BASES
# ============================================================================

async def example_individual_queries():
    """Examples of querying individual knowledge bases."""
    
    print("\n📊 Example 3: Individual Knowledge Base Queries")
    print("="*50)
    
    # Query only private papers
    print("\n🔍 Querying Private Papers Only:")
    private_response = await query_private_papers(
        "Summarize the methodology used in my transformer papers. "
        "What were the main experimental results and limitations?"
    )
    
    # Query only ArXiv
    print("\n🔍 Querying ArXiv Papers Only:")
    arxiv_response = await query_arxiv_papers(
        "What are the most recent and influential papers on vision transformers? "
        "Focus on papers from 2023-2024 and their novel contributions."
    )
    
    return private_response, arxiv_response

# ============================================================================
# EXAMPLE 4: COMPREHENSIVE CROSS-DATABASE ANALYSIS
# ============================================================================

async def example_comprehensive_analysis():
    """Example of using the full research team for synthesis."""
    
    print("\n🎓 Example 4: Comprehensive Cross-Database Analysis")
    print("="*50)
    
    # Use the full team for synthesis
    comprehensive_response = await comprehensive_research_query(
        "Compare my findings on attention mechanisms with the latest "
        "ArXiv research. What new directions should I explore? "
        "Generate a literature review section suitable for a research paper."
    )
    
    return comprehensive_response

# ============================================================================
# EXAMPLE 5: FILTERED SEARCHES BY RESEARCH AREA
# ============================================================================

async def example_filtered_searches():
    """Examples of filtered searches by research area."""
    
    print("\n🔍 Example 5: Filtered Searches by Research Area")
    print("="*50)
    
    # Search by specific research area
    research_areas = ["machine_learning", "computer_vision", "nlp"]
    
    for area in research_areas:
        print(f"\n📂 Searching in {area}:")
        private_results, arxiv_results = await search_by_research_area(
            area=area,
            query="optimization techniques and training methods"
        )
        
        print(f"   Found {len(private_results)} private papers")
        for result in private_results[:3]:  # Show top 3
            print(f"   - {result.get('name', 'Unknown')}")
        
        print(f"   Found {len(arxiv_results)} ArXiv papers")
        for result in arxiv_results[:3]:  # Show top 3
            print(f"   - {result.get('name', 'Unknown')}")

# ============================================================================
# EXAMPLE 6: METHODOLOGY COMPARISON
# ============================================================================

async def example_methodology_comparison():
    """Example of comparing methodologies across papers."""
    
    print("\n⚖️ Example 6: Methodology Comparison")
    print("="*50)
    
    methodology_comparison = await compare_methodologies(
        "Compare the training methodologies used for large language models. "
        "Analyze differences in optimization algorithms, learning rate schedules, "
        "and regularization techniques. Provide quantitative comparisons where available."
    )
    
    return methodology_comparison

# ============================================================================
# EXAMPLE 7: LITERATURE REVIEW GENERATION
# ============================================================================

async def example_literature_review():
    """Example of generating a comprehensive literature review."""
    
    print("\n📝 Example 7: Literature Review Generation")
    print("="*50)
    
    # Generate literature review on a specific topic
    literature_review = await literature_review_writer.arun(
        """
        Generate a comprehensive literature review on "Attention Mechanisms in Deep Learning".
        
        Structure the review with the following sections:
        1. Introduction and Motivation
        2. Historical Development of Attention
        3. Types of Attention Mechanisms
        4. Applications in Different Domains
        5. Current Challenges and Limitations
        6. Future Research Directions
        7. Conclusion
        
        Include citations from both private papers and ArXiv research.
        Use formal academic writing style.
        """
    )
    
    return literature_review

# ============================================================================
# EXAMPLE 8: RESEARCH GAP ANALYSIS
# ============================================================================

async def example_research_gap_analysis():
    """Example of identifying research gaps."""
    
    print("\n🔍 Example 8: Research Gap Analysis")
    print("="*50)
    
    gap_analysis = await comparative_analyst.arun(
        """
        Analyze the current state of research in transformer architectures.
        
        1. What problems are well-solved by existing approaches?
        2. What are the main limitations and open challenges?
        3. Where are the research gaps that need attention?
        4. What novel approaches could address these gaps?
        5. Which areas show the most promise for future research?
        
        Consider both my private research and recent ArXiv papers.
        Provide specific recommendations for future research directions.
        """
    )
    
    return gap_analysis

# ============================================================================
# EXAMPLE 9: CITATION ANALYSIS AND IMPACT
# ============================================================================

async def example_citation_analysis():
    """Example of analyzing citation patterns and research impact."""
    
    print("\n📊 Example 9: Citation Analysis and Impact")
    print("="*50)
    
    citation_analysis = await arxiv_researcher.arun(
        """
        Analyze citation patterns and research impact in recent transformer papers.
        
        1. Which papers are most frequently cited?
        2. What are the key breakthrough papers that changed the field?
        3. What are the emerging research trends based on citation patterns?
        4. Which research areas are gaining the most attention?
        5. What factors contribute to high citation impact?
        
        Focus on papers from 2022-2024 and provide specific ArXiv IDs.
        """
    )
    
    return citation_analysis

# ============================================================================
# MAIN EXECUTION WITH ALL EXAMPLES
# ============================================================================

async def run_all_examples():
    """Run all examples sequentially."""
    
    print("🚀 Academic Research Assistant - Complete Examples")
    print("="*80)
    
    try:
        # Example 1: Upload private papers
        await example_upload_private_papers()
        
        # Example 2: Ingest ArXiv papers
        await example_ingest_arxiv_papers()
        
        # Example 3: Individual queries
        private_resp, arxiv_resp = await example_individual_queries()
        
        # Example 4: Comprehensive analysis
        comprehensive_resp = await example_comprehensive_analysis()
        
        # Example 5: Filtered searches
        await example_filtered_searches()
        
        # Example 6: Methodology comparison
        methodology_resp = await example_methodology_comparison()
        
        # Example 7: Literature review
        literature_resp = await example_literature_review()
        
        # Example 8: Research gap analysis
        gap_resp = await example_research_gap_analysis()
        
        # Example 9: Citation analysis
        citation_resp = await example_citation_analysis()
        
        print("\n✅ All examples completed successfully!")
        
    except Exception as e:
        print(f"\n❌ Error running examples: {e}")
        print("Make sure you have:")
        print("1. Valid OpenAI API key in environment")
        print("2. Required packages installed: pip install agno lancedb")
        print("3. PDF files in the specified paths for private papers")

# ============================================================================
# QUICK START EXAMPLES
# ============================================================================

async def quick_start():
    """Quick start with minimal setup."""
    
    print("⚡ Quick Start - Academic Research Assistant")
    print("="*50)
    
    # 1. Quick ArXiv ingestion
    print("1. Ingesting recent ArXiv papers on AI...")
    await ingest_arxiv_papers(
        topics=["Artificial Intelligence", "Machine Learning"],
        max_results=5
    )
    
    # 2. Quick query
    print("\n2. Querying ArXiv papers...")
    response = await query_arxiv_papers(
        "What are the latest developments in large language models?"
    )
    
    # 3. Quick literature review
    print("\n3. Generating literature review...")
    review = await literature_review_writer.arun(
        "Write a brief literature review on recent developments in AI."
    )
    
    print("\n✅ Quick start completed!")

if __name__ == "__main__":
    # Choose which example to run:
    
    # Option 1: Run all examples
    # asyncio.run(run_all_examples())
    
    # Option 2: Quick start
    asyncio.run(quick_start())
    
    # Option 3: Run specific examples
    # asyncio.run(example_comprehensive_analysis())
    # asyncio.run(example_literature_review())
