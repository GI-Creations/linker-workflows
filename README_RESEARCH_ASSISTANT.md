# Academic Research Assistant - Multi-Knowledge Base System

A sophisticated AI-powered research assistant that combines private paper collections with public ArXiv databases for comprehensive academic analysis.

## 🎯 Features

### 📚 **Dual Knowledge Base System**
- **Private Papers Library**: Upload and analyze your own research papers
- **ArXiv Academic Database**: Access and search public preprints
- **Hybrid Search**: Combine both sources for comprehensive analysis

### 🤖 **Specialized AI Agents**
- **Private Papers Analyst**: Analyzes your uploaded papers
- **ArXiv Researcher**: Searches recent academic developments
- **Comparative Analyst**: Synthesizes findings across sources
- **Literature Review Writer**: Generates academic reviews

### 🌐 **Web Interface**
- **AgentOS Integration**: Modern web-based interface
- **Real-time Collaboration**: Team-based research coordination
- **Session Management**: Persistent research sessions

## 🚀 Quick Start

### 1. Setup Environment
```bash
# Clone or download the files
git clone <repository> # or download files

# Run setup script
python research_setup.py

# Or install manually
pip install -r requirements_research.txt
```

### 2. Configure API Keys
Create/update `.env` file:
```env
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_ORG_ID=your_openai_org_id_here  # Optional
```

### 3. Add Your Papers
```bash
# Add PDF files to these directories:
papers/           # General research papers
my_research/      # Your personal papers
```

### 4. Run Examples
```bash
# Quick start with minimal setup
python research_assistant_examples.py

# Full example suite
python academic_research_assistant.py
```

### 5. Launch Web Interface
```bash
# Start the web server
python academic_research_assistant.py

# Access at: http://localhost:8000
```

## 📖 Usage Examples

### Upload Private Papers
```python
from academic_research_assistant import upload_private_papers

# Upload individual paper
await private_papers_kb.add_content_async(
    path="my_research/paper1.pdf",
    reader=research_paper_reader,
    metadata={
        "author": "Your Name",
        "year": 2024,
        "research_area": "machine_learning",
        "conference": "NeurIPS"
    }
)

# Bulk upload
papers = [
    {"path": "papers/paper1.pdf", "metadata": {"year": 2023}},
    {"path": "papers/paper2.pdf", "metadata": {"year": 2024}},
]
await upload_private_papers(paper_paths=[p["path"] for p in papers])
```

### Ingest ArXiv Papers
```python
from academic_research_assistant import ingest_arxiv_papers

# By topic
await ingest_arxiv_papers(
    topics=["Deep Learning", "Computer Vision"],
    max_results=20
)
```

### Query Knowledge Bases
```python
from academic_research_assistant import query_private_papers, query_arxiv_papers

# Query private papers only
response = await query_private_papers(
    "Summarize the methodology used in my transformer papers"
)

# Query ArXiv papers only
response = await query_arxiv_papers(
    "What are the most recent papers on vision transformers?"
)
```

### Comprehensive Analysis
```python
from academic_research_assistant import comprehensive_research_query

# Use full research team
response = await comprehensive_research_query(
    "Compare my findings on attention mechanisms with the latest "
    "ArXiv research. Generate a literature review section."
)
```

## 🏗️ Architecture

### Knowledge Bases
```
Private Papers Library
├── LanceDB Vector Store
├── OpenAI Embeddings (text-embedding-3-small)
├── PDF Reader with Academic Chunking
└── Metadata Management

ArXiv Academic Database
├── LanceDB Vector Store
├── OpenAI Embeddings
├── ArXiv API Integration
└── Automatic Metadata Extraction
```

### AI Agents
```
Research Team
├── Private Papers Analyst (GPT-4o)
├── ArXiv Researcher (GPT-4o)
├── Comparative Analyst (GPT-4o)
└── Literature Review Writer (GPT-4o)
```

### Web Interface
```
AgentOS Integration
├── FastAPI Backend
├── SQLite Session Management
├── Real-time WebSocket Communication
└── Interactive UI Components
```

## 📊 Advanced Features

### Filtered Searches
```python
# Search by research area
private_results, arxiv_results = await search_by_research_area(
    area="deep_learning",
    query="optimization techniques"
)
```

### Methodology Comparison
```python
# Compare approaches across papers
comparison = await compare_methodologies(
    "Compare training methodologies for large language models"
)
```

### Literature Review Generation
```python
# Generate structured reviews
review = await literature_review_writer.arun(
    "Generate a literature review on attention mechanisms "
    "with formal academic citations"
)
```

### Research Gap Analysis
```python
# Identify research opportunities
gaps = await comparative_analyst.arun(
    "Analyze current limitations and suggest future directions"
)
```

## 📁 Directory Structure

```
academic_research_assistant/
├── academic_research_assistant.py    # Main system
├── research_assistant_examples.py   # Usage examples
├── research_setup.py                # Setup script
├── requirements_research.txt        # Dependencies
├── README_RESEARCH_ASSISTANT.md     # This file
├── .env                             # Environment variables
├── papers/                          # Research papers
│   ├── neural_networks_2023.pdf
│   └── computer_vision_papers/
├── my_research/                     # Your papers
│   ├── my_first_paper.pdf
│   └── draft_papers/
├── tmp/                             # Temporary data
│   ├── lancedb/                     # Vector database
│   └── research_assistant.db       # Session data
└── exports/                         # Generated reports
```

## ⚙️ Configuration

### Environment Variables
```env
# Required
OPENAI_API_KEY=your_key_here

# Optional
OPENAI_ORG_ID=your_org_id
DEFAULT_MODEL=gpt-4o
EMBEDDING_MODEL=text-embedding-3-small
DB_PATH=tmp/research_assistant.db
LANCEDB_URI=tmp/lancedb
ARXIV_MAX_RESULTS=20
```

### Custom PDF Reader
```python
# Adjust chunking for academic papers
research_paper_reader = PDFReader(
    chunk_size=1500,      # Larger chunks for context
    chunk_overlap=200,    # Maintain context continuity
    extract_images=True,  # Extract figures and tables
    extract_tables=True   # Extract data tables
)
```

## 🌐 Web Interface

### Features
- **Interactive Chat**: Real-time conversation with research agents
- **Paper Management**: Upload, organize, and search papers
- **Visual Analytics**: Charts and graphs for research insights
- **Export Tools**: Download literature reviews and analyses
- **Team Collaboration**: Share insights with research teams

### Access
```bash
# Start the server
python academic_research_assistant.py

# Open browser
http://localhost:8000
```

## 📝 Example Workflows

### Literature Review Workflow
1. Upload relevant papers to private library
2. Ingest recent ArXiv papers on topic
3. Use comprehensive analysis to synthesize findings
4. Generate structured literature review
5. Export in academic format

### Research Gap Identification
1. Analyze existing papers in your field
2. Search recent ArXiv developments
3. Compare methodologies and findings
4. Identify limitations and open questions
5. Generate research proposal suggestions

### Methodology Comparison
1. Upload papers with different approaches
2. Use comparative analyst for detailed comparison
3. Generate tables comparing techniques
4. Identify best practices and innovations

## 🔧 Troubleshooting

### Common Issues

**PDF Upload Fails**
```bash
# Check PDF format and size
# Ensure PDF is text-based (not scanned images)
# Try with smaller PDFs first
```

**ArXiv API Errors**
```bash
# Check internet connection
# Verify ArXiv API accessibility
# Reduce max_results parameter
```

**Memory Issues**
```bash
# Reduce chunk_size in PDF reader
# Limit number of papers ingested at once
# Clear vector database: rm -rf tmp/lancedb/
```

**OpenAI API Errors**
```bash
# Verify API key in .env file
# Check OpenAI API credits
# Try with smaller requests first
```

### Performance Optimization

**Vector Database**
```python
# Use hybrid search for better results
search_type=SearchType.hybrid

# Adjust embedding dimensions
embedder=OpenAIEmbedder(dimensions=1536)
```

**Memory Management**
```python
# Process papers in batches
batch_size = 10
for i in range(0, len(papers), batch_size):
    batch = papers[i:i+batch_size]
    await upload_private_papers(batch)
```

## 🤝 Contributing

### Adding New Features
1. Create new agent in `academic_research_assistant.py`
2. Add example in `research_assistant_examples.py`
3. Update documentation
4. Test with sample data

### Custom Readers
```python
# Create custom PDF reader
class CustomPDFReader(PDFReader):
    def __init__(self, custom_config):
        super().__init__(**custom_config)
    
    def extract_metadata(self, pdf_path):
        # Custom metadata extraction
        pass
```

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- **Agno Framework**: For the multi-agent system
- **OpenAI**: For GPT-4 and embedding models
- **LanceDB**: For vector database functionality
- **ArXiv**: For academic paper access

## 📞 Support

For issues and questions:
1. Check the troubleshooting section
2. Review example files
3. Create an issue in the repository
4. Contact the development team

---

**Happy Researching! 🎓📚**
