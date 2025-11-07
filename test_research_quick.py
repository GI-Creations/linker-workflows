"""
Quick Test of Academic Research Assistant
Tests the system without requiring PDF files
"""

import asyncio
from academic_research_assistant import (
    arxiv_researcher,
    literature_review_writer,
    ingest_arxiv_papers,
    query_arxiv_papers
)

async def quick_test():
    """Quick test with ArXiv papers only (no PDF upload needed)."""
    
    print("🚀 Academic Research Assistant - Quick Test")
    print("="*60)
    print("This test will:")
    print("1. Ingest a few papers from ArXiv")
    print("2. Query the ArXiv knowledge base")
    print("3. Generate a brief literature review")
    print("="*60)
    
    try:
        # Test 1: Ingest ArXiv papers
        print("\n📚 Test 1: Ingesting ArXiv Papers")
        print("-"*60)
        await ingest_arxiv_papers(
            topics=["Large Language Models"],
            max_results=3  # Just 3 papers for quick test
        )
        
        # Test 2: Query ArXiv papers
        print("\n🔍 Test 2: Querying ArXiv Knowledge Base")
        print("-"*60)
        response = await query_arxiv_papers(
            "What are the key innovations in large language models?"
        )
        
        # Test 3: Generate brief literature review
        print("\n📝 Test 3: Generating Literature Review")
        print("-"*60)
        review = await literature_review_writer.arun(
            "Write a brief 2-paragraph literature review on recent "
            "developments in large language models based on ArXiv papers."
        )
        print(review.content)
        
        print("\n" + "="*60)
        print("✅ All tests completed successfully!")
        print("="*60)
        print("\n📝 Next Steps:")
        print("   1. Add your PDF papers to papers/ directory")
        print("   2. Run full examples: python research_assistant_examples.py")
        print("   3. Start web interface: python academic_research_assistant.py")
        
    except Exception as e:
        print(f"\n❌ Error during test: {e}")
        print("\nTroubleshooting:")
        print("   - Check your OPENAI_API_KEY in .env")
        print("   - Ensure internet connection for ArXiv access")
        print("   - Verify all packages installed: pip install -r requirements_research.txt")

if __name__ == "__main__":
    asyncio.run(quick_test())
