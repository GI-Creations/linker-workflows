"""
GitHub Integration - Simple Working Version
Uses your GitHub token from .env to extract repository information
"""

import os
import time
from dotenv import load_dotenv
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.tools.github import GithubTools
from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown

# Load environment variables
load_dotenv()

console = Console()

# Get GitHub token from environment
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

if not GITHUB_TOKEN:
    console.print("[red]❌ GITHUB_TOKEN not found in .env file![/red]")
    console.print("[yellow]Please add your GitHub token to .env:[/yellow]")
    console.print("GITHUB_TOKEN=your_token_here")
    exit(1)

console.print("[green]✅ GitHub token loaded from .env[/green]")

# ============================================================================
# STEP 1: Create GitHub Agent
# ============================================================================

def create_github_agent(repo_name: str) -> Agent:
    """Create an agent that can interact with GitHub"""
    
    # Use GPT-3.5-turbo for better rate limits
    model = OpenAIChat(id="gpt-3.5-turbo")
    console.print("[cyan]Using GPT-3.5-turbo via OpenAI[/cyan]")
    
    agent = Agent(
        name="GitHub Assistant",
        model=model,
        instructions=[
            f"You are a GitHub assistant analyzing the repository: {repo_name}",
            "Use your GitHub tools to answer questions about the repository.",
            "Provide detailed, well-formatted responses.",
            "Do NOT create any issues or pull requests unless explicitly asked.",
        ],
        tools=[GithubTools(access_token=GITHUB_TOKEN)],  # Pass token here
        markdown=True,
    )
    
    return agent

# ============================================================================
# MAIN WORKFLOW
# ============================================================================

def run_github_workflow(repo_name: str = "agno-agi/agno"):
    """Main workflow to interact with GitHub repository"""
    
    console.print(Panel.fit(
        f"[bold cyan]🚀 GitHub Integration Workflow[/bold cyan]\n\n"
        f"Repository: [green]{repo_name}[/green]\n"
        f"GitHub Token: [green]✅ Loaded from .env[/green]\n",
        title="GitHub Workflow",
        border_style="cyan"
    ))
    
    # Create GitHub agent
    console.print("\n[bold cyan]Creating GitHub Agent...[/bold cyan]")
    agent = create_github_agent(repo_name)
    console.print("[green]✅ Agent created successfully![/green]\n")
    
    # Example queries
    console.print("[bold yellow]📊 Running Example Queries...[/bold yellow]\n")
    
    # Query 1: Repository Overview
    console.print("[bold]1. Repository Overview[/bold]")
    console.print("-" * 70)
    try:
        response1 = agent.run(f"""
            Provide a comprehensive overview of the repository {repo_name} including:
            - Repository description and purpose
            - Main programming languages used
            - Number of stars, forks, and watchers
            - Recent activity summary
        """)
        console.print(Panel(Markdown(response1.content), title="Repository Overview", border_style="green"))
    except Exception as e:
        console.print(f"[red]❌ Error: {e}[/red]")
    
    # Wait to avoid rate limits
    time.sleep(2)
    
    # Query 2: Recent Pull Requests
    console.print("\n[bold]2. Recent Pull Requests[/bold]")
    console.print("-" * 70)
    try:
        response2 = agent.run(f"""
            List the 5 most recent pull requests in {repo_name}.
            For each PR, include:
            - PR number and title
            - Status (open/closed/merged)
            - Author
            - Creation date
        """)
        console.print(Panel(Markdown(response2.content), title="Recent Pull Requests", border_style="green"))
    except Exception as e:
        console.print(f"[red]❌ Error: {e}[/red]")
    
    # Wait to avoid rate limits
    time.sleep(2)
    
    # Query 3: Open Issues
    console.print("\n[bold]3. Open Issues Summary[/bold]")
    console.print("-" * 70)
    try:
        response3 = agent.run(f"""
            Summarize the open issues in {repo_name}:
            - Total number of open issues
            - List 3 most recent open issues with their titles
            - Common labels or themes
        """)
        console.print(Panel(Markdown(response3.content), title="Open Issues", border_style="green"))
    except Exception as e:
        console.print(f"[red]❌ Error: {e}[/red]")
    
    # Interactive Mode
    console.print("\n[bold yellow]💬 Interactive Mode[/bold yellow]")
    console.print("Ask questions about the repository (type 'exit' to quit)\n")
    
    while True:
        try:
            question = input("❓ Your question: ").strip()
            
            if question.lower() in ['exit', 'quit', 'q']:
                console.print("[yellow]👋 Exiting...[/yellow]")
                break
            
            if not question:
                continue
            
            console.print(f"\n[cyan]🔍 Querying GitHub...[/cyan]")
            response = agent.run(question)
            
            console.print(Panel(
                Markdown(response.content),
                title="Response",
                border_style="green"
            ))
            console.print()
            
        except KeyboardInterrupt:
            console.print("\n[yellow]👋 Exiting...[/yellow]")
            break
        except Exception as e:
            console.print(f"[red]❌ Error: {e}[/red]")
            continue
    
    # Summary
    console.print("\n" + "=" * 70)
    console.print(Panel.fit(
        f"[bold green]✅ GitHub Workflow Complete![/bold green]\n\n"
        f"Repository: {repo_name}\n"
        f"GitHub Token: ✅ Used from .env\n"
        f"Queries Executed: ✅\n\n"
        f"[cyan]You can:[/cyan]\n"
        f"  1. Re-run this script with a different repo\n"
        f"  2. Use the interactive mode to ask more questions\n"
        f"  3. Integrate this into your own workflows\n",
        title="Workflow Complete",
        border_style="green"
    ))

# ============================================================================
# COMMAND LINE INTERFACE
# ============================================================================

if __name__ == "__main__":
    import sys
    
    console.print("\n[bold cyan]🚀 GitHub Integration - AI-Powered Repository Analysis[/bold cyan]\n")
    
    # Always ask user for repository (even if provided via command line)
    console.print("[bold yellow]📦 Which repository would you like to analyze?[/bold yellow]\n")
    console.print("[dim]Examples:[/dim]")
    console.print("[dim]  • agno-agi/agno[/dim]")
    console.print("[dim]  • GI-Creations/Linker-2[/dim]")
    console.print("[dim]  • openai/openai-python[/dim]")
    console.print("[dim]  • microsoft/vscode[/dim]")
    console.print("[dim]  • tensorflow/tensorflow[/dim]\n")
    
    # Check if repo was provided via command line
    if len(sys.argv) > 1:
        default_repo = sys.argv[1]
        console.print(f"[dim]Command line argument detected: {default_repo}[/dim]")
        console.print(f"[dim]Press Enter to use it, or type a different repo:[/dim]\n")
        repo = input(f"Repository [{default_repo}]: ").strip()
        if not repo:
            repo = default_repo
    else:
        console.print("[cyan]Enter repository name (format: owner/repo):[/cyan]\n")
        repo = input("Repository: ").strip()
        
        # Keep asking until valid input
        while not repo or '/' not in repo:
            console.print("[red]❌ Invalid format! Please use: owner/repo[/red]\n")
            repo = input("Repository: ").strip()
    
    console.print(f"\n[green]✅ Selected repository: {repo}[/green]\n")
    run_github_workflow(repo)
