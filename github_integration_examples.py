"""
GitHub Integration Examples
Demonstrates different ways to use the GitHub documentation workflow
"""

import sys
sys.path.insert(0, '.')

from github_documentation_workflow import (
    run_github_documentation_workflow,
    batch_documentation_generation,
    search_only_mode,
    create_github_extraction_agent,
    create_documentation_agent,
    create_search_agent
)

# ============================================================================
# EXAMPLE 1: Single Repository Documentation
# ============================================================================

def example_1_single_repo():
    """Generate documentation for a single repository"""
    print("\n" + "=" * 70)
    print("EXAMPLE 1: Single Repository Documentation")
    print("=" * 70)
    
    # Generate documentation for Agno repository
    run_github_documentation_workflow("agno-agi/agno")

# ============================================================================
# EXAMPLE 2: Batch Documentation for Multiple Repos
# ============================================================================

def example_2_batch_repos():
    """Generate documentation for multiple repositories"""
    print("\n" + "=" * 70)
    print("EXAMPLE 2: Batch Documentation Generation")
    print("=" * 70)
    
    # List of repositories to document
    repos = [
        "agno-agi/agno",
        "openai/openai-python",
        "anthropics/anthropic-sdk-python"
    ]
    
    batch_documentation_generation(repos)

# ============================================================================
# EXAMPLE 3: Quick Search Mode
# ============================================================================

def example_3_search_mode():
    """Search existing documentation without regenerating"""
    print("\n" + "=" * 70)
    print("EXAMPLE 3: Quick Search Mode")
    print("=" * 70)
    
    # Search existing documentation for Agno
    search_only_mode("agno-agi/agno")

# ============================================================================
# EXAMPLE 4: Custom GitHub Extraction
# ============================================================================

def example_4_custom_extraction():
    """Custom GitHub information extraction"""
    print("\n" + "=" * 70)
    print("EXAMPLE 4: Custom GitHub Extraction")
    print("=" * 70)
    
    # Create GitHub extraction agent
    github_agent = create_github_extraction_agent("agno-agi/agno")
    
    # Custom query for specific information
    response = github_agent.run("""
        Analyze the agno-agi/agno repository and provide:
        
        1. List all issues with label 'bug' from the last 30 days
        2. For each issue, include:
           - Issue number and title
           - Creation date
           - Current status (open/closed)
           - Number of comments
           - Assignees
        
        Format the output as a markdown table.
    """)
    
    print(response.content)

# ============================================================================
# EXAMPLE 5: Programmatic Documentation Generation
# ============================================================================

def example_5_programmatic_docs():
    """Generate documentation programmatically"""
    print("\n" + "=" * 70)
    print("EXAMPLE 5: Programmatic Documentation")
    print("=" * 70)
    
    # Step 1: Extract GitHub info
    github_agent = create_github_extraction_agent("agno-agi/agno")
    github_info = github_agent.run("Provide a comprehensive overview of this repository")
    
    # Step 2: Generate documentation
    doc_agent = create_documentation_agent()
    documentation = doc_agent.run(f"""
        Based on this repository information:
        
        {github_info.content}
        
        Create a developer onboarding guide including:
        1. Quick Start (3 steps)
        2. Core Concepts (5 key concepts)
        3. First Example (working code)
        4. Common Patterns (3 patterns)
        5. Next Steps (3 recommendations)
    """)
    
    # Save to file
    with open("onboarding_guide.md", "w", encoding="utf-8") as f:
        f.write(documentation.content)
    
    print("✅ Onboarding guide saved to onboarding_guide.md")

# ============================================================================
# EXAMPLE 6: Multi-Repository Search
# ============================================================================

def example_6_multi_repo_search():
    """Search across multiple repositories"""
    print("\n" + "=" * 70)
    print("EXAMPLE 6: Multi-Repository Search")
    print("=" * 70)
    
    from agno.knowledge.json_knowledge_base import JSONKnowledgeBase
    from agno.vectordb.qdrant import Qdrant
    
    # First, generate documentation for multiple repos
    repos = ["agno-agi/agno", "openai/openai-python"]
    
    print("Generating documentation for multiple repositories...")
    for repo in repos:
        try:
            run_github_documentation_workflow(repo)
        except Exception as e:
            print(f"Error processing {repo}: {e}")
    
    # Create combined knowledge base
    kb = JSONKnowledgeBase(
        path="data/combined_github_docs.json",
        vector_db=Qdrant(
            collection="combined_github_docs",
            path="data/qdrant"
        )
    )
    
    # Create search agent for combined knowledge
    search_agent = create_search_agent(kb, "multiple-repos")
    
    # Search across all repositories
    questions = [
        "How do I create an AI agent?",
        "What's the difference between these frameworks?",
        "Show me authentication examples from both"
    ]
    
    for question in questions:
        print(f"\n❓ {question}")
        response = search_agent.run(question)
        print(f"💡 {response.content}\n")

# ============================================================================
# EXAMPLE 7: Export Documentation to PDF
# ============================================================================

def example_7_export_to_pdf():
    """Export documentation to PDF format"""
    print("\n" + "=" * 70)
    print("EXAMPLE 7: Export to PDF")
    print("=" * 70)
    
    try:
        from markdown import markdown
        import pdfkit
        
        # Generate documentation
        doc_agent = create_documentation_agent()
        github_agent = create_github_extraction_agent("agno-agi/agno")
        
        github_info = github_agent.run("Provide repository overview")
        documentation = doc_agent.run(f"Create comprehensive documentation based on: {github_info.content}")
        
        # Convert markdown to HTML
        html = markdown(documentation.content)
        
        # Add CSS styling
        styled_html = f"""
        <html>
        <head>
            <style>
                body {{ font-family: Arial, sans-serif; padding: 20px; }}
                h1 {{ color: #2c3e50; }}
                h2 {{ color: #34495e; }}
                code {{ background: #f4f4f4; padding: 2px 5px; }}
                pre {{ background: #f4f4f4; padding: 10px; }}
            </style>
        </head>
        <body>
            {html}
        </body>
        </html>
        """
        
        # Convert to PDF
        pdfkit.from_string(styled_html, "documentation.pdf")
        
        print("✅ Documentation exported to documentation.pdf")
        
    except ImportError:
        print("❌ Please install: pip install markdown pdfkit")
        print("   Also install wkhtmltopdf: https://wkhtmltopdf.org/")

# ============================================================================
# EXAMPLE 8: Automated Nightly Documentation Updates
# ============================================================================

def example_8_scheduled_updates():
    """Example of scheduled documentation updates"""
    print("\n" + "=" * 70)
    print("EXAMPLE 8: Scheduled Updates (Concept)")
    print("=" * 70)
    
    # This would typically run as a cron job
    # Example cron: 0 2 * * * python github_integration_examples.py scheduled
    
    print("""
    To set up nightly documentation updates:
    
    1. Create a cron job (Linux/Mac):
       crontab -e
       
    2. Add this line (runs at 2 AM daily):
       0 2 * * * cd /path/to/project && python github_integration_examples.py scheduled
    
    3. Or use Task Scheduler (Windows):
       - Open Task Scheduler
       - Create Basic Task
       - Set trigger: Daily at 2:00 AM
       - Action: Start program
       - Program: python
       - Arguments: github_integration_examples.py scheduled
    
    4. Or use GitHub Actions (CI/CD):
       # .github/workflows/docs-update.yml
       name: Update Documentation
       on:
         schedule:
           - cron: '0 2 * * *'  # 2 AM daily
       jobs:
         update-docs:
           runs-on: ubuntu-latest
           steps:
             - uses: actions/checkout@v2
             - name: Generate docs
               run: python github_integration_examples.py scheduled
    """)
    
    # Actual update logic
    repos = [
        "myorg/repo1",
        "myorg/repo2",
        "myorg/repo3"
    ]
    
    print(f"\nUpdating documentation for {len(repos)} repositories...")
    batch_documentation_generation(repos)
    print("✅ Nightly update complete!")

# ============================================================================
# EXAMPLE 9: Custom Search Agent with Filters
# ============================================================================

def example_9_custom_search():
    """Create a custom search agent with specific focus"""
    print("\n" + "=" * 70)
    print("EXAMPLE 9: Custom Search Agent")
    print("=" * 70)
    
    from agno.agent import Agent
    from agno.models.openai import OpenAIChat
    from agno.knowledge.json_knowledge_base import JSONKnowledgeBase
    from agno.vectordb.qdrant import Qdrant
    import os
    
    # Create knowledge base
    kb = JSONKnowledgeBase(
        path="data/github_docs_agno-agi_agno.json",
        vector_db=Qdrant(
            collection="github_docs_agno-agi_agno",
            path="data/qdrant"
        )
    )
    
    # Create custom search agent focused on security
    security_agent = Agent(
        name="Security Documentation Assistant",
        model=OpenAIChat(id="moonshotai/kimi-k2") if os.getenv("OPENROUTER_API_KEY") else OpenAIChat(),
        knowledge_base=kb,
        instructions=[
            "You are a security documentation specialist.",
            "Focus on security-related aspects of the documentation.",
            "When answering questions:",
            "- Prioritize security implications",
            "- Highlight authentication and authorization",
            "- Mention best practices",
            "- Warn about potential vulnerabilities",
            "- Recommend security tools and libraries",
        ],
        markdown=True,
        search_knowledge=True,
    )
    
    # Security-focused questions
    questions = [
        "How should I handle API keys?",
        "What are the authentication options?",
        "Are there any security considerations?",
        "How do I secure my agents?"
    ]
    
    for question in questions:
        print(f"\n🔒 {question}")
        response = security_agent.run(question)
        print(response.content)

# ============================================================================
# EXAMPLE 10: Compare Multiple Repositories
# ============================================================================

def example_10_compare_repos():
    """Compare features across multiple repositories"""
    print("\n" + "=" * 70)
    print("EXAMPLE 10: Repository Comparison")
    print("=" * 70)
    
    repos = [
        "agno-agi/agno",
        "openai/openai-python",
        "anthropics/anthropic-sdk-python"
    ]
    
    github_agent = create_github_extraction_agent(repos[0])
    
    comparison_query = f"""
    I want to compare these AI framework repositories:
    {', '.join(repos)}
    
    For each repository, provide:
    1. Main purpose and use case
    2. Key features (top 5)
    3. Technology stack
    4. Community size (stars, forks)
    5. Recent activity (last update, number of contributors)
    
    Then create a comparison table showing:
    - Feature availability across frameworks
    - Ease of use rating (1-5)
    - Documentation quality (1-5)
    - Community support (1-5)
    - Recommendation for different use cases
    """
    
    response = github_agent.run(comparison_query)
    print(response.content)

# ============================================================================
# MAIN EXECUTION
# ============================================================================

if __name__ == "__main__":
    import sys
    
    examples = {
        "1": ("Single Repository", example_1_single_repo),
        "2": ("Batch Repositories", example_2_batch_repos),
        "3": ("Search Mode", example_3_search_mode),
        "4": ("Custom Extraction", example_4_custom_extraction),
        "5": ("Programmatic Docs", example_5_programmatic_docs),
        "6": ("Multi-Repo Search", example_6_multi_repo_search),
        "7": ("Export to PDF", example_7_export_to_pdf),
        "8": ("Scheduled Updates", example_8_scheduled_updates),
        "9": ("Custom Search", example_9_custom_search),
        "10": ("Compare Repos", example_10_compare_repos),
    }
    
    if len(sys.argv) > 1:
        choice = sys.argv[1]
        
        if choice == "scheduled":
            # Run scheduled update
            example_8_scheduled_updates()
        elif choice in examples:
            # Run specific example
            name, func = examples[choice]
            print(f"\n🚀 Running Example {choice}: {name}")
            func()
        elif choice == "all":
            # Run all examples
            for num, (name, func) in examples.items():
                print(f"\n{'=' * 70}")
                print(f"🚀 Example {num}: {name}")
                print('=' * 70)
                try:
                    func()
                except Exception as e:
                    print(f"❌ Error: {e}")
    else:
        # Show menu
        print("\n" + "=" * 70)
        print("GitHub Integration Examples")
        print("=" * 70)
        print("\nAvailable examples:")
        for num, (name, _) in examples.items():
            print(f"  {num}. {name}")
        print("\nUsage:")
        print("  python github_integration_examples.py <example_number>")
        print("  python github_integration_examples.py all  # Run all examples")
        print("\nExample:")
        print("  python github_integration_examples.py 1")
