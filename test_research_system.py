"""
Test Academic Research Assistant System
Quick verification that everything is working
"""

import os
import sys
from pathlib import Path

def test_imports():
    """Test that all required packages can be imported."""
    print("🔍 Testing package imports...")
    
    packages = {
        "agno": "Agno framework",
        "lancedb": "LanceDB vector database",
        "openai": "OpenAI API",
        "dotenv": "Environment variables",
        "requests": "HTTP requests",
    }
    
    failed = []
    for package, description in packages.items():
        try:
            __import__(package)
            print(f"   ✅ {package} - {description}")
        except ImportError:
            print(f"   ❌ {package} - {description} (NOT INSTALLED)")
            failed.append(package)
    
    return len(failed) == 0

def test_environment():
    """Test environment configuration."""
    print("\n🔍 Testing environment configuration...")
    
    from dotenv import load_dotenv
    load_dotenv()
    
    openai_key = os.getenv("OPENAI_API_KEY")
    if openai_key and openai_key != "your_openai_api_key_here":
        print("   ✅ OPENAI_API_KEY is configured")
        return True
    else:
        print("   ⚠️  OPENAI_API_KEY not configured")
        print("   Please update your .env file with a valid OpenAI API key")
        return False

def test_directories():
    """Test that required directories exist."""
    print("\n🔍 Testing directory structure...")
    
    required_dirs = [
        "tmp/lancedb/private_papers",
        "tmp/lancedb/arxiv_papers",
        "papers",
        "my_research",
    ]
    
    all_exist = True
    for directory in required_dirs:
        if Path(directory).exists():
            print(f"   ✅ {directory}")
        else:
            print(f"   ❌ {directory} (MISSING)")
            all_exist = False
    
    return all_exist

def test_agno_components():
    """Test Agno components can be imported."""
    print("\n🔍 Testing Agno components...")
    
    try:
        from agno.agent import Agent
        print("   ✅ Agent")
        
        from agno.knowledge import Knowledge
        print("   ✅ Knowledge")
        
        from agno.models.openai import OpenAIChat
        print("   ✅ OpenAIChat")
        
        from agno.team import Team
        print("   ✅ Team")
        
        from agno.vectordb.lancedb import LanceDb
        print("   ✅ LanceDb")
        
        return True
    except ImportError as e:
        print(f"   ❌ Import error: {e}")
        return False

def test_simple_agent():
    """Test creating a simple agent (without API call)."""
    print("\n🔍 Testing agent creation...")
    
    try:
        from agno.agent import Agent
        from agno.models.openai import OpenAIChat
        
        # Create a simple agent (no API call)
        agent = Agent(
            name="Test Agent",
            model=OpenAIChat(id="gpt-4o"),
            instructions=["You are a test agent."],
        )
        
        print("   ✅ Agent created successfully")
        print(f"   Agent name: {agent.name}")
        return True
    except Exception as e:
        print(f"   ❌ Error creating agent: {e}")
        return False

def main():
    """Run all tests."""
    print("🚀 Academic Research Assistant - System Test")
    print("="*50)
    
    results = {
        "Imports": test_imports(),
        "Environment": test_environment(),
        "Directories": test_directories(),
        "Agno Components": test_agno_components(),
        "Agent Creation": test_simple_agent(),
    }
    
    # Summary
    print("\n" + "="*50)
    print("📊 Test Summary")
    print("="*50)
    
    passed = sum(results.values())
    total = len(results)
    
    for test_name, result in results.items():
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"   {status} - {test_name}")
    
    print(f"\n   Score: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n✅ All tests passed! System is ready to use.")
        print("\n📝 Next steps:")
        print("   1. Add PDF papers to papers/ directory")
        print("   2. Run: python research_assistant_examples.py")
        print("   3. Or start web interface: python academic_research_assistant.py")
    else:
        print("\n⚠️  Some tests failed. Please fix the issues:")
        if not results["Imports"]:
            print("   - Install missing packages: pip install -r requirements_research.txt")
        if not results["Environment"]:
            print("   - Configure OPENAI_API_KEY in .env file")
        if not results["Directories"]:
            print("   - Run: python quick_setup.py")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
