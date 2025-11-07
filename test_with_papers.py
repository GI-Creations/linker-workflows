"""
Simple Test Script - Test Your Knowledge Base with Papers
"""

import asyncio
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

# Check for papers first
def check_papers():
    """Check if papers exist."""
    print("🔍 Checking for PDF papers...")
    
    papers_dir = Path("papers")
    my_research_dir = Path("my_research")
    
    papers = list(papers_dir.glob("**/*.pdf"))
    my_papers = list(my_research_dir.glob("**/*.pdf"))
    
    all_papers = papers + my_papers
    
    if not all_papers:
        print("❌ No PDF files found!")
        print("\n📝 To add papers:")
        print("   1. Copy PDF files to: papers/")
        print("   2. Or copy to: my_research/")
        print("   3. Then run this script again")
        return False
    
    print(f"✅ Found {len(all_papers)} PDF papers:")
    for i, paper in enumerate(all_papers[:10], 1):
        print(f"   {i}. {paper.name}")
    if len(all_papers) > 10:
        print(f"   ... and {len(all_papers) - 10} more")
    
    return True

async def test_knowledge_base():
    """Test the knowledge base with your papers."""
    
    print("\n🚀 Testing Knowledge Base")
    print("="*50)
    
    # Import after checking papers
    try:
        from academic_research_assistant import (
            private_papers_kb,
            private_papers_analyst
        )
    except Exception as e:
        print(f"❌ Error importing: {e}")
        return
    
    # Test queries
    test_queries = [
        "What papers do I have in my knowledge base?",
        "Summarize the main topics in my papers",
        "What methodologies are discussed in my papers?"
    ]
    
    print("\n📝 Running test queries...")
    
    for i, query in enumerate(test_queries, 1):
        print(f"\n{i}. Query: {query}")
        print("-"*50)
        
        try:
            response = await private_papers_analyst.arun(query)
            print(f"Response: {response.content[:300]}...")
        except Exception as e:
            print(f"❌ Error: {e}")
    
    print("\n✅ Test complete!")

async def main():
    """Main test function."""
    
    print("🧪 Knowledge Base Test Script")
    print("="*50)
    
    # Check for papers
    if not check_papers():
        print("\n💡 Quick tip: Download sample papers from ArXiv:")
        print("   https://arxiv.org/abs/1706.03762 (Attention is All You Need)")
        print("   https://arxiv.org/abs/2005.14165 (GPT-3)")
        return
    
    # Ask if papers are already in knowledge base
    print("\n❓ Have you already run 'python quick_add_papers.py'?")
    response = input("   (y/n): ").strip().lower()
    
    if response != 'y':
        print("\n⚠️  Please run this first:")
        print("   python quick_add_papers.py")
        print("\n   This will create your knowledge base and add papers.")
        return
    
    # Test the knowledge base
    await test_knowledge_base()

if __name__ == "__main__":
    asyncio.run(main())
