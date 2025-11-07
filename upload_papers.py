"""
Simple Paper Upload Helper

This script helps you upload papers and shows you exactly where to put them
"""

import os
import shutil
from pathlib import Path

def show_upload_instructions():
    """Show clear instructions for uploading papers."""
    
    print("📚 How to Upload Research Papers")
    print("="*50)
    
    # Show current directories
    base_path = Path("C:/Users/omkar/Downloads/Linker0511")
    papers_dir = base_path / "papers"
    my_research_dir = base_path / "my_research"
    
    print(f"\n📁 Your Paper Directories:")
    print(f"   General Papers: {papers_dir}")
    print(f"   Your Papers:     {my_research_dir}")
    
    # Check current contents
    papers_files = list(papers_dir.glob("*.pdf"))
    my_research_files = list(my_research_dir.glob("*.pdf"))
    
    print(f"\n📊 Current Status:")
    print(f"   Papers directory:     {len(papers_files)} PDF files")
    print(f"   My research directory: {len(my_research_files)} PDF files")
    
    if papers_files:
        print(f"\n📄 Files in papers/:")
        for i, file in enumerate(papers_files, 1):
            print(f"   {i}. {file.name}")
    
    if my_research_files:
        print(f"\n📄 Files in my_research/:")
        for i, file in enumerate(my_research_files, 1):
            print(f"   {i}. {file.name}")
    
    print(f"\n🔧 Upload Methods:")
    print(f"   1. Copy/paste PDF files to the directories above")
    print(f"   2. Drag and drop files into the folders")
    print(f"   3. Use this script to copy from another location")
    
    return papers_dir, my_research_dir

def copy_papers_from_location():
    """Copy papers from a user-specified location."""
    
    print(f"\n📋 Copy Papers from Another Location")
    print("-"*50)
    
    # Get source directory from user
    source_dir = input("   Enter path to your papers directory: ").strip()
    
    if not source_dir:
        print("   ⚠️  No path provided")
        return
    
    source_path = Path(source_dir)
    if not source_path.exists():
        print(f"   ❌ Directory does not exist: {source_dir}")
        return
    
    # Find PDF files
    pdf_files = list(source_path.glob("**/*.pdf"))
    if not pdf_files:
        print(f"   ❌ No PDF files found in: {source_dir}")
        return
    
    print(f"   📄 Found {len(pdf_files)} PDF files:")
    for i, file in enumerate(pdf_files[:10], 1):
        print(f"      {i}. {file.name}")
    if len(pdf_files) > 10:
        print(f"      ... and {len(pdf_files) - 10} more")
    
    # Ask destination
    print(f"\n   Where to copy?")
    print(f"      1. papers/ (general research papers)")
    print(f"      2. my_research/ (your personal papers)")
    
    choice = input("   Enter choice (1 or 2): ").strip()
    
    if choice == "1":
        dest_dir = Path("papers")
    elif choice == "2":
        dest_dir = Path("my_research")
    else:
        print("   ❌ Invalid choice")
        return
    
    # Copy files
    print(f"\n   📁 Copying files to {dest_dir}/...")
    
    copied = 0
    for pdf_file in pdf_files:
        try:
            dest_path = dest_dir / pdf_file.name
            shutil.copy2(pdf_file, dest_path)
            copied += 1
            print(f"      ✅ {pdf_file.name}")
        except Exception as e:
            print(f"      ❌ {pdf_file.name} - {e}")
    
    print(f"\n   ✅ Successfully copied {copied} files!")

def create_sample_papers():
    """Create sample paper files for testing."""
    
    print(f"\n📝 Create Sample Papers (for testing)")
    print("-"*50)
    
    # Create sample content
    sample_content = """
% Sample Research Paper
\\title{Sample Machine Learning Paper}
\\author{Your Name}
\\date{2024}

\\begin{document}
\\maketitle

\\section{Introduction}
This is a sample research paper for testing the knowledge base system.

\\section{Methodology}
We describe our methodology here...

\\section{Results}
Our results show...

\\section{Conclusion}
We conclude that...
\\end{document}
"""
    
    # Create sample papers
    sample_papers = [
        ("papers/sample_ml_paper.tex", sample_content),
        ("papers/sample_nlp_paper.tex", sample_content.replace("Machine Learning", "Natural Language Processing")),
        ("my_research/my_sample_paper.tex", sample_content.replace("Sample", "My Personal"))
    ]
    
    created = 0
    for file_path, content in sample_papers:
        try:
            Path(file_path).parent.mkdir(parents=True, exist_ok=True)
            with open(file_path, "w") as f:
                f.write(content)
            created += 1
            print(f"   ✅ Created: {file_path}")
        except Exception as e:
            print(f"   ❌ Error creating {file_path}: {e}")
    
    if created > 0:
        print(f"\n   📝 Created {created} sample files")
        print(f"   💡 Note: These are .tex files, not PDFs")
        print(f"   💡 Please add actual PDF files for the system to work")

def main():
    """Main function."""
    
    print("🚀 Paper Upload Helper")
    print("="*50)
    
    while True:
        print(f"\n📋 Choose an option:")
        print(f"   1. Show upload instructions")
        print(f"   2. Copy papers from another location")
        print(f"   3. Create sample files (for testing)")
        print(f"   4. Exit")
        
        choice = input(f"\n   Enter choice (1-4): ").strip()
        
        if choice == "1":
            show_upload_instructions()
        elif choice == "2":
            copy_papers_from_location()
        elif choice == "3":
            create_sample_papers()
        elif choice == "4":
            print(f"\n   👋 Goodbye!")
            break
        else:
            print(f"   ❌ Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
