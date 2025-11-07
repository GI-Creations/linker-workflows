"""
Quick Setup for Academic Research Assistant
Minimal setup without package installation
"""

import os
from pathlib import Path

def quick_setup():
    """Quick setup with minimal configuration."""
    
    print("⚡ Academic Research Assistant - Quick Setup")
    print("="*50)
    
    # Create directories
    print("\n📁 Creating directories...")
    directories = [
        "tmp/lancedb/private_papers",
        "tmp/lancedb/arxiv_papers",
        "papers",
        "my_research",
        "exports",
        "logs"
    ]
    
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
    print("   ✅ Directories created")
    
    # Create .env if doesn't exist
    env_file = Path(".env")
    if not env_file.exists():
        print("\n📝 Creating .env file...")
        env_content = """# Academic Research Assistant Environment Variables

# Required: OpenAI API Key
OPENAI_API_KEY=your_openai_api_key_here

# Optional: OpenAI Organization ID
OPENAI_ORG_ID=your_openai_org_id_here
"""
        with open(env_file, "w") as f:
            f.write(env_content)
        print("   ✅ .env file created")
    else:
        print("\n✅ .env file already exists")
    
    # Create papers README
    papers_readme = Path("papers/README.md")
    if not papers_readme.exists():
        print("\n📄 Creating papers README...")
        readme_content = """# Research Papers Directory

Add your PDF research papers to this directory.

## Structure
```
papers/
├── paper1.pdf
├── paper2.pdf
└── subdirectories/
    └── more_papers.pdf
```

## Supported Formats
- PDF files (.pdf)
- Academic papers, preprints, conference proceedings
- Both text-based and scanned PDFs (OCR will be applied)

## Metadata
Papers will be automatically indexed with:
- Title
- Authors
- Abstract
- Publication date
- Citations
"""
        with open(papers_readme, "w") as f:
            f.write(readme_content)
        print("   ✅ Papers README created")
    
    # Check environment
    print("\n🔍 Checking environment...")
    openai_key = os.getenv("OPENAI_API_KEY")
    if openai_key and openai_key != "your_openai_api_key_here":
        print("   ✅ OPENAI_API_KEY is set")
    else:
        print("   ⚠️  OPENAI_API_KEY not set - update .env file")
    
    # Summary
    print("\n" + "="*50)
    print("✅ Quick Setup Complete!")
    print("="*50)
    print("\n📝 Next Steps:")
    print("   1. Update .env with your OpenAI API key")
    print("   2. Install packages: pip install -r requirements_research.txt")
    print("   3. Add PDF papers to papers/ directory")
    print("   4. Run examples: python research_assistant_examples.py")
    print("\n💡 Tip: Check README_RESEARCH_ASSISTANT.md for full documentation")

if __name__ == "__main__":
    quick_setup()
