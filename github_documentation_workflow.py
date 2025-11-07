"""
GitHub Integration with LLM-Powered Documentation Search

This workflow:
1. Connects to GitHub repositories
2. Extracts repository information (PRs, issues, code, README)
3. Generates detailed product documentation
4. Creates a searchable knowledge base
5. Enables LLM-powered search capabilities

Architecture:
GitHub → Agent Tools → Documentation Generation → Knowledge Base → LLM Search
"""

import os
import json
from typing import List, Dict, Any
from dotenv import load_dotenv
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.tools.github import GithubTools
from agno.knowledge.json_knowledge_base import JSONKnowledgeBase
from agno.vectordb.qdrant import Qdrant
from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown

# Load environment variables
load_dotenv()

console = Console()

# ============================================================================
# CONFIGURATION
# ============================================================================

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
DEFAULT_REPO = "agno-agi/agno"  # Default repository

if not GITHUB_TOKEN:
    console.print("[red]❌ GITHUB_TOKEN not found in environment variables![/red]")
    console.print("[yellow]Please set your GitHub token:[/yellow]")
    console.print("export GITHUB_TOKEN=your_token_here")
    exit(1)

if not OPENROUTER_API_KEY:
    console.print("[yellow]⚠️  OPENROUTER_API_KEY not found. Using default OpenAI.[/yellow]")

# ============================================================================
# STEP 1: GitHub Information Extraction Agent
# ============================================================================

def create_github_extraction_agent(repo_name: str) -> Agent:
    """Create an agent that extracts information from GitHub"""
    
    agent = Agent(
        name="GitHub Data Extractor",
        model=OpenAIChat(id="moonshotai/kimi-k2") if OPENROUTER_API_KEY else OpenAIChat(),
        instructions=[
            f"You are a GitHub data extraction specialist analyzing the repository: {repo_name}",
            "Extract comprehensive information about the repository.",
            "Focus on:",
            "- Repository overview and purpose",
            "- Recent pull requests (open and closed)",
            "- Active issues and their status",
            "- Repository statistics (stars, forks, contributors)",
            "- Main technologies and frameworks used",
            "- Key features and capabilities",
            "Provide detailed, structured information.",
            "DO NOT create any issues or pull requests.",
        ],
        tools=[GithubTools()],
        markdown=True,
        show_tool_calls=True,
    )
    
    return agent

# ============================================================================
# STEP 2: Documentation Generation Agent
# ============================================================================

def create_documentation_agent() -> Agent:
    """Create an agent that generates product documentation"""
    
    agent = Agent(
        name="Documentation Writer",
        model=OpenAIChat(id="moonshotai/kimi-k2") if OPENROUTER_API_KEY else OpenAIChat(),
        instructions=[
            "You are a technical documentation specialist.",
            "Create comprehensive, well-structured product documentation.",
            "Documentation should include:",
            "1. Executive Summary (100 words)",
            "2. Product Overview (150 words)",
            "3. Key Features (200 words)",
            "4. Technical Architecture (200 words)",
            "5. Getting Started Guide (150 words)",
            "6. API Reference (if applicable)",
            "7. Common Use Cases (150 words)",
            "8. Troubleshooting (100 words)",
            "Use markdown formatting for clarity.",
            "Include code examples where relevant.",
            "Make it actionable and developer-friendly.",
        ],
        markdown=True,
    )
    
    return agent

# ============================================================================
# STEP 3: Knowledge Base Creation
# ============================================================================

def create_documentation_knowledge_base(docs: Dict[str, str], repo_name: str) -> JSONKnowledgeBase:
    """Create a searchable knowledge base from documentation"""
    
    console.print("\n[cyan]📚 Creating knowledge base...[/cyan]")
    
    # Prepare documents for knowledge base
    documents = []
    
    # Add repository overview
    if "overview" in docs:
        documents.append({
            "name": f"{repo_name}_overview",
            "content": docs["overview"],
            "meta_data": {"type": "overview", "repo": repo_name}
        })
    
    # Add features documentation
    if "features" in docs:
        documents.append({
            "name": f"{repo_name}_features",
            "content": docs["features"],
            "meta_data": {"type": "features", "repo": repo_name}
        })
    
    # Add technical documentation
    if "technical" in docs:
        documents.append({
            "name": f"{repo_name}_technical",
            "content": docs["technical"],
            "meta_data": {"type": "technical", "repo": repo_name}
        })
    
    # Add getting started guide
    if "getting_started" in docs:
        documents.append({
            "name": f"{repo_name}_getting_started",
            "content": docs["getting_started"],
            "meta_data": {"type": "guide", "repo": repo_name}
        })
    
    # Create JSON knowledge base
    kb = JSONKnowledgeBase(
        path=f"data/github_docs_{repo_name.replace('/', '_')}.json",
        vector_db=Qdrant(
            collection=f"github_docs_{repo_name.replace('/', '_')}",
            path="data/qdrant"
        )
    )
    
    # Load documents into knowledge base
    kb.load_documents(documents, upsert=True)
    
    console.print(f"[green]✅ Knowledge base created with {len(documents)} documents[/green]")
    
    return kb

# ============================================================================
# STEP 4: LLM-Powered Search Agent
# ============================================================================

def create_search_agent(knowledge_base: JSONKnowledgeBase, repo_name: str) -> Agent:
    """Create an agent with LLM-powered search capabilities"""
    
    agent = Agent(
        name="Documentation Search Assistant",
        model=OpenAIChat(id="moonshotai/kimi-k2") if OPENROUTER_API_KEY else OpenAIChat(),
        knowledge_base=knowledge_base,
        instructions=[
            f"You are a documentation search assistant for the {repo_name} repository.",
            "Help users find information in the documentation.",
            "Use the knowledge base to retrieve relevant information.",
            "Provide accurate, helpful answers with code examples when applicable.",
            "If information is not in the knowledge base, say so clearly.",
            "Always cite the source of your information.",
            "Be concise but comprehensive.",
        ],
        markdown=True,
        search_knowledge=True,  # Enable vector search
        read_chat_history=True,
    )
    
    return agent

# ============================================================================
# MAIN WORKFLOW
# ============================================================================

def run_github_documentation_workflow(repo_name: str = DEFAULT_REPO):
    """Main workflow execution"""
    
    console.print(Panel.fit(
        f"[bold cyan]🚀 GitHub Documentation Workflow[/bold cyan]\n\n"
        f"Repository: [green]{repo_name}[/green]\n"
        f"Steps:\n"
        f"1. Extract GitHub repository information\n"
        f"2. Generate comprehensive documentation\n"
        f"3. Create searchable knowledge base\n"
        f"4. Enable LLM-powered search\n",
        title="GitHub Integration",
        border_style="cyan"
    ))
    
    # Step 1: Extract GitHub information
    console.print("\n[bold cyan]Step 1: Extracting GitHub Information[/bold cyan]")
    console.print("=" * 70)
    
    github_agent = create_github_extraction_agent(repo_name)
    
    extraction_query = f"""
    Analyze the repository {repo_name} and provide:
    1. Repository overview and purpose
    2. List of recent pull requests (last 5)
    3. Active issues summary
    4. Repository statistics
    5. Main technologies used
    6. Key features
    
    Format the response clearly with sections.
    """
    
    github_info = github_agent.run(extraction_query)
    console.print(Panel(
        Markdown(github_info.content),
        title="GitHub Repository Information",
        border_style="green"
    ))
    
    # Step 2: Generate documentation
    console.print("\n[bold cyan]Step 2: Generating Product Documentation[/bold cyan]")
    console.print("=" * 70)
    
    doc_agent = create_documentation_agent()
    
    documentation_query = f"""
    Based on this GitHub repository information:
    
    {github_info.content}
    
    Create comprehensive product documentation including:
    1. Executive Summary
    2. Product Overview
    3. Key Features (detailed)
    4. Technical Architecture
    5. Getting Started Guide
    6. Common Use Cases
    7. Troubleshooting Tips
    
    Make it developer-friendly with code examples.
    """
    
    documentation = doc_agent.run(documentation_query)
    console.print(Panel(
        Markdown(documentation.content),
        title="Generated Documentation",
        border_style="green"
    ))
    
    # Save documentation to file
    docs_file = f"docs_{repo_name.replace('/', '_')}.md"
    with open(docs_file, "w", encoding="utf-8") as f:
        f.write(documentation.content)
    console.print(f"[green]✅ Documentation saved to {docs_file}[/green]")
    
    # Step 3: Create knowledge base
    console.print("\n[bold cyan]Step 3: Creating Knowledge Base[/bold cyan]")
    console.print("=" * 70)
    
    # Parse documentation into sections
    docs_dict = {
        "overview": github_info.content,
        "features": documentation.content,
        "technical": documentation.content,
        "getting_started": documentation.content
    }
    
    kb = create_documentation_knowledge_base(docs_dict, repo_name)
    
    # Step 4: Enable LLM-powered search
    console.print("\n[bold cyan]Step 4: Enabling LLM-Powered Search[/bold cyan]")
    console.print("=" * 70)
    
    search_agent = create_search_agent(kb, repo_name)
    
    console.print(Panel(
        "[green]✅ Search agent ready![/green]\n\n"
        "You can now ask questions about the repository.\n"
        "Examples:\n"
        "  • What are the main features?\n"
        "  • How do I get started?\n"
        "  • What technologies are used?\n"
        "  • Show me code examples\n",
        title="LLM Search Ready",
        border_style="green"
    ))
    
    # Interactive search session
    console.print("\n[bold yellow]💬 Interactive Search Session[/bold yellow]")
    console.print("Ask questions about the repository (type 'exit' to quit)\n")
    
    while True:
        try:
            question = input("❓ Your question: ").strip()
            
            if question.lower() in ['exit', 'quit', 'q']:
                console.print("[yellow]👋 Exiting search session...[/yellow]")
                break
            
            if not question:
                continue
            
            console.print(f"\n[cyan]🔍 Searching documentation...[/cyan]")
            response = search_agent.run(question)
            
            console.print(Panel(
                Markdown(response.content),
                title="Search Result",
                border_style="green"
            ))
            console.print()
            
        except KeyboardInterrupt:
            console.print("\n[yellow]👋 Exiting search session...[/yellow]")
            break
        except Exception as e:
            console.print(f"[red]❌ Error: {e}[/red]")
            continue
    
    # Summary
    console.print("\n" + "=" * 70)
    console.print(Panel.fit(
        f"[bold green]✅ GitHub Documentation Workflow Complete![/bold green]\n\n"
        f"📊 Summary:\n"
        f"  • Repository: {repo_name}\n"
        f"  • Documentation generated: {docs_file}\n"
        f"  • Knowledge base created: ✅\n"
        f"  • LLM search enabled: ✅\n\n"
        f"[cyan]You can now:[/cyan]\n"
        f"  1. Read the documentation: {docs_file}\n"
        f"  2. Re-run this script to search again\n"
        f"  3. Integrate the search agent into your application\n",
        title="Workflow Complete",
        border_style="green"
    ))

# ============================================================================
# ADDITIONAL FEATURES
# ============================================================================

def batch_documentation_generation(repos: List[str]):
    """Generate documentation for multiple repositories"""
    
    console.print(Panel.fit(
        f"[bold cyan]📚 Batch Documentation Generation[/bold cyan]\n\n"
        f"Processing {len(repos)} repositories...\n",
        title="Batch Mode",
        border_style="cyan"
    ))
    
    for i, repo in enumerate(repos, 1):
        console.print(f"\n[bold]Repository {i}/{len(repos)}: {repo}[/bold]")
        console.print("-" * 70)
        try:
            run_github_documentation_workflow(repo)
        except Exception as e:
            console.print(f"[red]❌ Error processing {repo}: {e}[/red]")
            continue
    
    console.print("\n[green]✅ Batch documentation generation complete![/green]")

def search_only_mode(repo_name: str = DEFAULT_REPO):
    """Quick search mode (assumes knowledge base exists)"""
    
    console.print(Panel.fit(
        f"[bold cyan]🔍 Quick Search Mode[/bold cyan]\n\n"
        f"Repository: [green]{repo_name}[/green]\n",
        title="Search Mode",
        border_style="cyan"
    ))
    
    # Load existing knowledge base
    kb = JSONKnowledgeBase(
        path=f"data/github_docs_{repo_name.replace('/', '_')}.json",
        vector_db=Qdrant(
            collection=f"github_docs_{repo_name.replace('/', '_')}",
            path="data/qdrant"
        )
    )
    
    search_agent = create_search_agent(kb, repo_name)
    
    console.print("[green]✅ Search agent loaded![/green]\n")
    console.print("Ask questions about the repository (type 'exit' to quit)\n")
    
    while True:
        try:
            question = input("❓ Your question: ").strip()
            
            if question.lower() in ['exit', 'quit', 'q']:
                break
            
            if not question:
                continue
            
            response = search_agent.run(question)
            console.print(Panel(
                Markdown(response.content),
                title="Search Result",
                border_style="green"
            ))
            console.print()
            
        except KeyboardInterrupt:
            break
        except Exception as e:
            console.print(f"[red]❌ Error: {e}[/red]")

# ============================================================================
# COMMAND LINE INTERFACE
# ============================================================================

if __name__ == "__main__":
    import sys
    
    console.print("\n[bold cyan]GitHub Integration with LLM-Powered Documentation Search[/bold cyan]\n")
    
    # Check command line arguments
    if len(sys.argv) > 1:
        mode = sys.argv[1]
        
        if mode == "batch" and len(sys.argv) > 2:
            # Batch mode: python github_documentation_workflow.py batch repo1 repo2 repo3
            repos = sys.argv[2:]
            batch_documentation_generation(repos)
        
        elif mode == "search" and len(sys.argv) > 2:
            # Search only: python github_documentation_workflow.py search owner/repo
            repo = sys.argv[2]
            search_only_mode(repo)
        
        else:
            # Single repo: python github_documentation_workflow.py owner/repo
            repo = sys.argv[1]
            run_github_documentation_workflow(repo)
    else:
        # Interactive mode - ask for repository
        console.print("[yellow]Enter repository name (format: owner/repo)[/yellow]")
        console.print(f"[dim]Press Enter for default: {DEFAULT_REPO}[/dim]\n")
        
        repo = input("Repository: ").strip()
        if not repo:
            repo = DEFAULT_REPO
        
        run_github_documentation_workflow(repo)
