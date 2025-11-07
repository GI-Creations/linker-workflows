"""
Batch Podcast Creation Script

Processes multiple companies and generates podcasts for each.
"""

import asyncio
from pathlib import Path
from podcast_creation_workflow import add_investor_presentation, add_brokerage_report, create_podcast

async def batch_create_podcasts():
    """
    Batch process multiple companies for podcast creation.
    """
    
    print("\n" + "="*60)
    print("🎙️  Batch Podcast Creation")
    print("="*60 + "\n")
    
    # Define your companies and topics
    companies = [
        {
            "name": "Apple Inc Q4 2024 Analysis",
            "session_id": "apple_q4_2024",
            "investor_docs": [
                "reports/investor_presentations/Apple_Q4_2024.pdf",
            ],
            "brokerage_docs": [
                "reports/brokerage_reports/Goldman_Sachs_Apple.pdf",
                "reports/brokerage_reports/Morgan_Stanley_Apple.pdf",
            ]
        },
        # Add more companies as needed
        # {
        #     "name": "Microsoft Q4 2024 Analysis",
        #     "session_id": "msft_q4_2024",
        #     "investor_docs": ["reports/investor_presentations/MSFT_Q4_2024.pdf"],
        #     "brokerage_docs": ["reports/brokerage_reports/MSFT_Analysis.pdf"],
        # },
    ]
    
    for idx, company in enumerate(companies, 1):
        print(f"\n{'─'*60}")
        print(f"Processing {idx}/{len(companies)}: {company['name']}")
        print(f"{'─'*60}\n")
        
        # Add investor documents
        print("📊 Adding investor presentations...")
        for doc_path in company.get("investor_docs", []):
            if Path(doc_path).exists():
                await add_investor_presentation(
                    file_path=doc_path,
                    name=f"{company['name']} - Investor Presentation"
                )
            else:
                print(f"   ⚠️  File not found: {doc_path}")
        
        # Add brokerage documents
        print("\n📈 Adding brokerage reports...")
        for doc_path in company.get("brokerage_docs", []):
            if Path(doc_path).exists():
                await add_brokerage_report(
                    file_path=doc_path,
                    name=f"{company['name']} - Brokerage Report"
                )
            else:
                print(f"   ⚠️  File not found: {doc_path}")
        
        # Create podcast
        print(f"\n🎙️  Creating podcast for {company['name']}...")
        await create_podcast(
            company_name=company["name"],
            session_id=company.get("session_id")
        )
        
        print(f"\n✅ Completed: {company['name']}")
    
    print("\n" + "="*60)
    print("✅ All podcasts created successfully!")
    print("="*60 + "\n")

async def scan_and_process_all():
    """
    Automatically scan directories and process all available documents.
    """
    
    print("\n" + "="*60)
    print("🔍 Auto-Scan and Process")
    print("="*60 + "\n")
    
    investor_dir = Path("reports/investor_presentations")
    brokerage_dir = Path("reports/brokerage_reports")
    
    # Create directories if they don't exist
    investor_dir.mkdir(parents=True, exist_ok=True)
    brokerage_dir.mkdir(parents=True, exist_ok=True)
    
    # Find all PDFs
    investor_pdfs = list(investor_dir.glob("*.pdf"))
    brokerage_pdfs = list(brokerage_dir.glob("*.pdf"))
    
    print(f"📊 Found {len(investor_pdfs)} investor presentations")
    print(f"📈 Found {len(brokerage_pdfs)} brokerage reports\n")
    
    if not investor_pdfs and not brokerage_pdfs:
        print("❌ No documents found. Add PDFs to:")
        print(f"   - {investor_dir}")
        print(f"   - {brokerage_dir}")
        return
    
    # Add all investor presentations
    if investor_pdfs:
        print("Adding investor presentations...")
        for pdf in investor_pdfs:
            await add_investor_presentation(
                file_path=str(pdf),
                name=f"Investor Presentation - {pdf.stem}"
            )
    
    # Add all brokerage reports
    if brokerage_pdfs:
        print("\nAdding brokerage reports...")
        for pdf in brokerage_pdfs:
            await add_brokerage_report(
                file_path=str(pdf),
                name=f"Brokerage Report - {pdf.stem}"
            )
    
    # Create podcast
    print("\n" + "─"*60)
    topic = input("Enter topic/company name for podcast: ").strip()
    if not topic:
        topic = "Investment Research Analysis"
    
    await create_podcast(company_name=topic)
    
    print("\n✅ Processing complete!")

async def interactive_mode():
    """
    Interactive mode for adding documents and creating podcasts.
    """
    
    print("\n" + "="*60)
    print("🎙️  Interactive Podcast Creation")
    print("="*60 + "\n")
    
    while True:
        print("\nOptions:")
        print("1. Add investor presentation")
        print("2. Add brokerage report")
        print("3. Create podcast")
        print("4. Auto-scan and process all")
        print("5. Exit")
        
        choice = input("\nSelect option (1-5): ").strip()
        
        if choice == "1":
            file_path = input("Enter path to investor presentation PDF: ").strip()
            name = input("Enter name (optional): ").strip()
            if Path(file_path).exists():
                await add_investor_presentation(file_path=file_path, name=name or None)
            else:
                print("❌ File not found")
        
        elif choice == "2":
            file_path = input("Enter path to brokerage report PDF: ").strip()
            name = input("Enter name (optional): ").strip()
            if Path(file_path).exists():
                await add_brokerage_report(file_path=file_path, name=name or None)
            else:
                print("❌ File not found")
        
        elif choice == "3":
            company = input("Enter company/topic name: ").strip()
            if company:
                await create_podcast(company_name=company)
        
        elif choice == "4":
            await scan_and_process_all()
        
        elif choice == "5":
            print("\n👋 Goodbye!")
            break
        
        else:
            print("❌ Invalid option")

if __name__ == "__main__":
    import sys
    
    print("\n🎙️  Podcast Creation - Batch Processor")
    print("="*60)
    print("\nSelect mode:")
    print("1. Batch process (predefined companies)")
    print("2. Auto-scan and process all documents")
    print("3. Interactive mode")
    
    mode = input("\nEnter mode (1-3): ").strip()
    
    if mode == "1":
        asyncio.run(batch_create_podcasts())
    elif mode == "2":
        asyncio.run(scan_and_process_all())
    elif mode == "3":
        asyncio.run(interactive_mode())
    else:
        print("❌ Invalid mode")
        sys.exit(1)
