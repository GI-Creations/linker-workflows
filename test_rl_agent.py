"""
Test RL Agent - Quick verification that the agent can query papers
"""

import asyncio
from dotenv import load_dotenv

load_dotenv()

from agno.knowledge import Knowledge
from agno.knowledge.embedder.openai import OpenAIEmbedder
from agno.vectordb.lancedb import LanceDb, SearchType
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.db.sqlite import SqliteDb

async def test_rl_agent():
    """Test the RL agent with your papers."""
    
    print("🧪 Testing RL Agent")
    print("="*60)
    
    # Connect to existing RL papers database
    print("\n📚 Connecting to RL Papers Database...")
    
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
    print("✅ Connected to database")
    
    # Create agent
    print("\n🤖 Creating RL Papers Agent...")
    
    db = SqliteDb(
        db_file="tmp/rl_papers.db",
        session_table="rl_sessions",
        knowledge_table="rl_knowledge",
    )
    
    agent = Agent(
        name="RL Papers Analyst",
        role="Analyze reinforcement learning research papers",
        model=OpenAIChat(id="gpt-4o"),
        knowledge=rl_papers_kb,
        search_knowledge=True,
        db=db,
        instructions=[
            "Analyze papers on reinforcement learning for large language models.",
            "Focus on RL techniques, methodologies, and findings.",
            "Always cite specific papers when referencing content.",
            "Provide clear and detailed analysis."
        ],
        markdown=True,
        add_history_to_context=True,
    )
    print(f"✅ Agent created: {agent.name}")
    
    # Test queries
    print("\n🔍 Testing Agent with Queries...")
    
    test_queries = [
        "What papers do I have in my RL database?",
        "Summarize the main RL techniques discussed in my papers",
        "What are the key findings about RL for LLM reasoning?"
    ]
    
    for i, query in enumerate(test_queries, 1):
        print(f"\n{'='*60}")
        print(f"📝 Query {i}: {query}")
        print("="*60)
        
        try:
            response = await agent.arun(query)
            print(f"\n✅ Response received:")
            print(f"{response.content}")
            
            if i < len(test_queries):
                print(f"\n⏸️  Press Enter for next query...")
                input()
                
        except Exception as e:
            print(f"❌ Error: {e}")
            import traceback
            traceback.print_exc()
    
    print(f"\n{'='*60}")
    print(f"✅ Testing Complete!")
    print("="*60)
    
    return agent


async def quick_query(question: str):
    """Quick single query."""
    
    print(f"🔍 Quick Query: {question}")
    print("="*60)
    
    # First, verify database has data
    print("\n📊 Verifying database...")
    
    # Connect to database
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
    
    # Test if database has data
    try:
        test_results = rl_papers_kb.search(
            query="reinforcement learning",
            num_documents=1
        )
        if test_results:
            print(f"✅ Database has data ({len(test_results)} results found)")
        else:
            print("⚠️  Database appears empty")
            print("\n💡 Run this first to load papers:")
            print("   python fix_rl_database.py")
            return
    except Exception as e:
        print(f"⚠️  Could not verify database: {e}")
        print("   Continuing anyway...")
    
    # Create agent
    print("\n🤖 Creating agent...")
    db = SqliteDb(
        db_file="tmp/rl_papers.db",
        session_table="rl_sessions",
        knowledge_table="rl_knowledge",
    )
    
    agent = Agent(
        name="RL Papers Analyst",
        role="Analyze reinforcement learning research papers",
        model=OpenAIChat(id="gpt-4o"),
        knowledge=rl_papers_kb,
        search_knowledge=True,
        db=db,
        instructions=[
            "Analyze papers on reinforcement learning for large language models.",
            "Focus on RL techniques, methodologies, and findings.",
            "Always cite specific papers when referencing content.",
        ],
        markdown=True,
    )
    print("✅ Agent ready")
    
    # Query
    print(f"\n💬 Querying agent...")
    try:
        response = await agent.arun(question)
        print(f"\n✅ Response:")
        print("="*60)
        print(response.content)
        print("="*60)
    except Exception as e:
        print(f"❌ Error: {e}")
        print("\n💡 Troubleshooting:")
        print("   1. Make sure papers are loaded: python fix_rl_database.py")
        print("   2. Check API key: type .env | findstr OPENAI_API_KEY")
        import traceback
        traceback.print_exc()


async def main():
    """Main function."""
    
    import sys
    
    if len(sys.argv) > 1:
        # Quick query mode
        question = " ".join(sys.argv[1:])
        await quick_query(question)
    else:
        # Full test mode
        await test_rl_agent()


if __name__ == "__main__":
    asyncio.run(main())
