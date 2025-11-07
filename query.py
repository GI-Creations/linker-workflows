"""
Simple Query Interface - Query ANY Knowledge Base

Usage:
    python query.py "your question here"
    python query.py "your question" --kb rl
    python query.py "your question" --kb arxiv
    python query.py "your question" --kb all
    python query.py "your question" --kb team
"""

import asyncio
import sys
from unified_query_system import (
    query_rl_papers,
    query_arxiv_papers,
    query_all_papers,
    query_with_team,
    compare_across_knowledge_bases
)

async def main():
    """Main query function."""
    
    # Parse arguments
    if len(sys.argv) < 2:
        print("❌ No question provided")
        print("\nUsage:")
        print("   python query.py \"your question\"")
        print("   python query.py \"your question\" --kb rl")
        print("   python query.py \"your question\" --kb arxiv")
        print("   python query.py \"your question\" --kb all")
        print("   python query.py \"your question\" --kb team")
        print("   python query.py \"your question\" --kb compare")
        return
    
    question = sys.argv[1]
    
    # Determine target knowledge base
    kb_target = "team"  # default
    if len(sys.argv) >= 4 and sys.argv[2] == "--kb":
        kb_target = sys.argv[3]
    
    # Query the appropriate knowledge base
    print(f"🔍 Querying: {kb_target}")
    print(f"Question: {question}")
    print("="*60)
    
    try:
        if kb_target == "rl":
            await query_rl_papers(question)
        elif kb_target == "arxiv":
            await query_arxiv_papers(question)
        elif kb_target == "all":
            await query_all_papers(question)
        elif kb_target == "team":
            await query_with_team(question)
        elif kb_target == "compare":
            await compare_across_knowledge_bases(question)
        else:
            print(f"❌ Invalid knowledge base: {kb_target}")
            print("   Use: rl, arxiv, all, team, or compare")
    except Exception as e:
        print(f"❌ Error: {e}")
        print("\n💡 Tip: Make sure you've run setup first:")
        print("   python unified_query_system.py")

if __name__ == "__main__":
    asyncio.run(main())
