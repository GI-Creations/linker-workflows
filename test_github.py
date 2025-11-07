"""
Quick test of GitHub integration
"""

import os
from dotenv import load_dotenv
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.tools.github import GithubTools

# Load environment
load_dotenv()

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

print("=" * 70)
print("GitHub Integration Test")
print("=" * 70)
print()

# Check token
if not GITHUB_TOKEN:
    print("❌ GITHUB_TOKEN not found in .env")
    exit(1)

print(f"✅ GitHub token loaded: {GITHUB_TOKEN[:20]}...")
print()

# Create agent
print("Creating GitHub agent...")
try:
    # Configure model - use GPT-4 for reliability
    print("Using GPT-4 via OpenAI...")
    model = OpenAIChat(id="gpt-4")
    
    agent = Agent(
        name="GitHub Test Agent",
        model=model,
        instructions=[
            "You are a GitHub assistant.",
            "Answer questions about repositories concisely.",
        ],
        tools=[GithubTools(access_token=GITHUB_TOKEN)],  # Pass token
        markdown=True,
    )
    print("✅ Agent created successfully!")
    print()
except Exception as e:
    print(f"❌ Error creating agent: {e}")
    exit(1)

# Test query
print("Testing with repository: agno-agi/agno")
print("-" * 70)
print()

try:
    response = agent.run("What is the agno-agi/agno repository about? Give me a brief 2-sentence summary.")
    print("✅ Query successful!")
    print()
    print("Response:")
    print("-" * 70)
    print(response.content)
    print("-" * 70)
    print()
    print("✅ GitHub integration is working!")
except Exception as e:
    print(f"❌ Error running query: {e}")
    import traceback
    traceback.print_exc()
