# Complete Guide: Adding Research Papers and Creating Knowledge Bases

This guide shows you how to add research papers to your Academic Research Assistant and create custom knowledge bases with names and descriptions.

## 🎯 What You'll Learn

1. **Add research papers** from your local files
2. **Create custom knowledge bases** with specific names and descriptions
3. **Organize papers** by research area, project, or topic
4. **Create specialized agents** for each knowledge base
5. **Query your papers** with natural language

## 📁 Quick Start Options

### Option 1: Interactive Quick Start (Recommended for beginners)
```bash
python quick_add_papers.py
```
This script will:
- Ask you for knowledge base name and description
- Automatically find your PDF files
- Create the knowledge base and add papers
- Create a specialized agent
- Test the system with your papers

### Option 2: Template Method (For custom setups)
```bash
python knowledge_base_template.py
```
Copy and modify the template to create your own custom knowledge bases.

### Option 3: Full Control (Advanced users)
```bash
python add_papers_guide.py
```
Complete guide with multiple examples and full control over all parameters.

## 🗂️ File Organization

### Directory Structure
```
your_project/
├── papers/                    # General research papers
│   ├── ml_paper1.pdf
│   ├── deep_learning.pdf
│   └── computer_vision/
│       ├── object_detection.pdf
│       └── image_classification.pdf
├── my_research/               # Your personal papers
│   ├── my_first_paper.pdf
│   ├── conference_proceedings.pdf
│   └── draft_papers/
│       ├── draft_1.pdf
│       └── draft_2.pdf
└── tmp/lancedb/               # Vector database storage
    ├── ml_research_papers/
    ├── computer_vision_papers/
    └── personal_research_papers/
```

### Supported File Formats
- ✅ PDF files (.pdf)
- ✅ Text-based PDFs (preferred)
- ✅ Scanned PDFs (OCR will be applied)
- ✅ Papers with figures and tables
- ✅ Academic papers, preprints, conference proceedings

## 📝 Step-by-Step Guide

### Step 1: Organize Your Papers

1. **Create directories** for your papers:
   ```bash
   mkdir papers
   mkdir my_research
   mkdir papers/computer_vision
   mkdir papers/nlp
   ```

2. **Add your PDF files** to the appropriate directories:
   ```bash
   # Copy your papers to the directories
   cp /path/to/your/papers/*.pdf papers/
   cp /path/to/your/personal/papers/*.pdf my_research/
   ```

### Step 2: Choose Your Method

#### Method A: Interactive Quick Start
```bash
python quick_add_papers.py
```

Follow the prompts:
1. Enter knowledge base name (e.g., "My ML Research")
2. Enter description (e.g., "Collection of machine learning papers")
3. Enter research area (e.g., "machine_learning")
4. The script will automatically find and add your papers

#### Method B: Template Customization
1. Open `knowledge_base_template.py`
2. Modify the configuration section:
   ```python
   KB_NAME = "Your Research Name"
   KB_DESCRIPTION = "Your description"
   RESEARCH_AREA = "your_research_area"
   PAPERS_DIRECTORY = "your_papers"
   ```
3. Run the script

#### Method C: Full Programmatic Control
```python
from add_papers_guide import create_custom_knowledge_base, add_papers_to_knowledge_base

# Create knowledge base
kb = create_custom_knowledge_base(
    kb_name="My Research Papers",
    kb_description="Collection of my published papers",
    table_name="my_research_papers",
    research_area="machine_learning"
)

# Add papers
await add_papers_to_knowledge_base(
    kb=kb,
    paper_paths=["papers/paper1.pdf", "papers/paper2.pdf"],
    metadata={
        "author": "Your Name",
        "year": "2024",
        "conference": "NeurIPS"
    }
)
```

### Step 3: Query Your Papers

Once your knowledge base is created, you can query it:

```python
from agno.agent import Agent
from agno.models.openai import OpenAIChat

# Create agent for your knowledge base
agent = Agent(
    name="Research Analyst",
    model=OpenAIChat(id="gpt-4o"),
    knowledge=your_knowledge_base,
    search_knowledge=True,
    instructions=["Analyze research papers and findings"]
)

# Query your papers
response = await agent.arun("What are the main methodologies in my papers?")
print(response.content)
```

## 🔧 Advanced Configuration

### Custom PDF Reader Settings
```python
research_reader = PDFReader(
    chunk_size=1500,          # Larger chunks for academic context
    chunk_overlap=200,        # Maintain context between chunks
    extract_images=True,      # Extract figures and diagrams
    extract_tables=True       # Extract data tables
)
```

### Knowledge Base Metadata
```python
metadata = {
    "research_area": "machine_learning",
    "year": "2024",
    "conference": "NeurIPS",
    "keywords": ["deep_learning", "neural_networks"],
    "author": "Your Name",
    "institution": "Your University",
    "peer_reviewed": True,
    "status": "published"
}
```

### Agent Instructions
```python
instructions = [
    "You are an expert in machine learning research.",
    "Focus on methodologies, experimental results, and innovations.",
    "Always cite specific papers and authors when referencing content.",
    "Identify key contributions and limitations of each approach.",
    "Compare different techniques and their applications."
]
```

## 📊 Examples

### Example 1: Machine Learning Knowledge Base
```python
# Create ML knowledge base
ml_kb = create_custom_knowledge_base(
    kb_name="Machine Learning Research",
    kb_description="Collection of ML papers on deep learning and optimization",
    table_name="ml_research_papers",
    research_area="machine_learning"
)

# Add ML papers
await add_papers_to_knowledge_base(
    kb=ml_kb,
    paper_paths=[
        "papers/transformer_paper.pdf",
        "papers/optimization_methods.pdf",
        "papers/neural_architectures.pdf"
    ],
    metadata={
        "research_area": "machine_learning",
        "conference": "NeurIPS",
        "keywords": ["deep_learning", "transformers", "optimization"]
    }
)
```

### Example 2: Personal Research Knowledge Base
```python
# Create personal knowledge base
personal_kb = create_custom_knowledge_base(
    kb_name="My Research Papers",
    kb_description="My personal collection of published and draft papers",
    table_name="personal_research_papers",
    research_area="personal_research"
)

# Add your papers
await add_papers_to_knowledge_base(
    kb=personal_kb,
    paper_paths=[
        "my_research/my_first_paper.pdf",
        "my_research/conference_proceedings.pdf"
    ],
    metadata={
        "author": "Your Name",
        "institution": "Your University",
        "personal_collection": True
    }
)
```

### Example 3: Multi-Domain Knowledge Base
```python
# Create knowledge base for multiple research areas
multi_domain_kb = create_custom_knowledge_base(
    kb_name="Multi-Domain Research",
    kb_description="Research papers spanning multiple domains",
    table_name="multi_domain_papers",
    research_area="interdisciplinary"
)

# Add papers from different domains
papers = [
    {"path": "papers/nlp/transformer_paper.pdf", "metadata": {"domain": "nlp"}},
    {"path": "papers/vision/object_detection.pdf", "metadata": {"domain": "computer_vision"}},
    {"path": "papers/medical/clinical_study.pdf", "metadata": {"domain": "medical"}}
]

await add_papers_to_knowledge_base(
    kb=multi_domain_kb,
    paper_paths=[p["path"] for p in papers],
    metadata={"interdisciplinary": True}
)
```

## 🔍 Query Examples

### Basic Queries
```python
# General overview
response = await agent.arun("What are the main research topics in my papers?")

# Specific methodology
response = await agent.arun("What methodologies are used for object detection?")

# Recent findings
response = await agent.arun("What are the most recent findings in transformer architectures?")
```

### Advanced Queries
```python
# Comparative analysis
response = await agent.arun(
    "Compare the performance of different optimization algorithms "
    "mentioned in my papers. Which one works best for large models?"
)

# Research gap identification
response = await agent.arun(
    "Based on my papers, what are the research gaps and future directions "
    "in natural language processing?"
)

# Literature review generation
response = await agent.arun(
    "Generate a literature review on deep learning architectures "
    "based on my papers, including proper citations."
)
```

## 🛠️ Troubleshooting

### Common Issues

**1. No PDF files found**
```
❌ No PDF files found in 'papers/' directory!
```
**Solution:** Add PDF files to the papers/ directory or specify the correct path.

**2. Memory errors with large papers**
```
❌ Error: Out of memory while processing paper
```
**Solution:** Reduce chunk_size in PDFReader or process papers in smaller batches.

**3. API key errors**
```
❌ OPENAI_API_KEY not set
```
**Solution:** Set your OpenAI API key in the .env file.

**4. Database errors**
```
❌ Error creating vector database
```
**Solution:** Clear the database and try again:
```bash
rm -rf tmp/lancedb/
python quick_setup.py
```

### Performance Tips

1. **Chunk Size:** Use larger chunks (1500-2000) for academic papers
2. **Batch Processing:** Add papers in batches of 10-20 at a time
3. **Metadata:** Add descriptive metadata for better search results
4. **Hybrid Search:** Use hybrid search for best results

## 📚 Best Practices

1. **Organize papers** by research area or project
2. **Use descriptive names** for knowledge bases
3. **Add comprehensive metadata** for better categorization
4. **Create specialized agents** for each research area
5. **Regular updates** as you add new papers
6. **Backup your database** regularly

## 🎯 Next Steps

1. **Add your papers** using one of the methods above
2. **Create specialized agents** for different research areas
3. **Set up the web interface** for interactive querying
4. **Integrate with other tools** like ArXiv, GitHub, etc.
5. **Share knowledge bases** with your research team

---

## 📞 Support

For issues and questions:
1. Check the troubleshooting section above
2. Review the example scripts
3. Test with the quick start script first
4. Create an issue in the repository

**Happy Researching! 🎓📚**
