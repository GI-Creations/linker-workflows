# Podcast Creation Workflow - Model Configuration

## ✅ Updated Model Architecture

The workflow now uses a hybrid model approach optimized for each task:

---

## 🤖 Model Assignment by Component

### **Stage 1: Analysis & Retrieval (OpenAI GPT-4o)**

#### 1. Equity Research Analyst
- **Model**: `OpenAI GPT-4o`
- **Purpose**: Analyze investor presentations
- **Tasks**: 
  - Search investor presentations knowledge base
  - Extract financial metrics and company strategy
  - Provide 10-section JP Morgan-style analysis

#### 2. Brokerage Report Analyst
- **Model**: `OpenAI GPT-4o`
- **Purpose**: Analyze brokerage reports
- **Tasks**:
  - Search brokerage reports knowledge base
  - Extract analyst recommendations and target prices
  - Provide 9-section market analysis

#### 3. Research Team Coordinator
- **Model**: `OpenAI GPT-4o`
- **Purpose**: Coordinate between analysts
- **Tasks**:
  - Manage team workflow
  - Query both knowledge bases
  - Ensure comprehensive coverage

#### 4. Vector Embeddings & Search
- **Model**: `OpenAI text-embedding-3-small`
- **Purpose**: Document embeddings and semantic search
- **Dimensions**: 1536

---

### **Stage 2: Synthesis & Transcript (KimiK2/GPT-4o via OpenRouter)**

#### 5. Research Synthesizer
- **Model**: `openai/gpt-4o (via OpenRouter)`
- **Purpose**: Combine analyses into cohesive narrative
- **Tasks**:
  - Synthesize equity and brokerage insights
  - Create investment thesis
  - Generate comprehensive research report
  - **Output**: Transcript for Notion

#### 6. Notion Content Creator
- **Model**: `openai/gpt-4o (via OpenRouter)`
- **Purpose**: Format content for Notion
- **Tasks**:
  - Structure research for professional presentation
  - Create clear sections and headings
  - **Output**: Saved to Notion page `2a2f4fd993ce801aa971cb00c5eef6a8`

---

### **Stage 3: Podcast Generation (KimiK2/GPT-4o via OpenRouter)**

#### 7. Podcast Script Writer
- **Model**: `openai/gpt-4o (via OpenRouter)`
- **Purpose**: Transform research into engaging podcast
- **Tasks**:
  - Convert technical analysis to conversational format
  - Create storytelling narrative
  - Limit to 2000 characters for audio
  - **Input**: Content from Notion
  - **Output**: Podcast script

#### 8. Audio Producer
- **Model**: `openai/gpt-4o (via OpenRouter)`
- **Purpose**: Generate audio using Eleven Labs
- **Tasks**:
  - Convert script to audio via Eleven Labs API
  - Save MP3 files to `podcast_audio/` folder
  - **Input**: Podcast script
  - **Output**: Professional MP3 audio

---

## 📊 Workflow Flow Diagram

```
┌─────────────────────────────────────────────────────────────┐
│              STAGE 1: ANALYSIS (OpenAI GPT-4o)              │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  📊 Investor Presentations KB  →  Equity Analyst           │
│  (OpenAI Embeddings)                   ↓                    │
│                                    Research Team            │
│  📈 Brokerage Reports KB       →  Brokerage Analyst        │
│  (OpenAI Embeddings)                   ↓                    │
│                               Detailed Analysis Output      │
│                                                             │
└────────────────────────────┬────────────────────────────────┘
                             ↓
┌─────────────────────────────────────────────────────────────┐
│      STAGE 2: SYNTHESIS (KimiK2 via OpenRouter)             │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  Analysis Output  →  Research Synthesizer                   │
│                              ↓                              │
│                      Comprehensive Report                    │
│                              ↓                              │
│                     Notion Content Creator                   │
│                              ↓                              │
│              📄 Saved to Notion Page                        │
│              (2a2f4fd993ce801aa971cb00c5eef6a8)             │
│                                                             │
└────────────────────────────┬────────────────────────────────┘
                             ↓
┌─────────────────────────────────────────────────────────────┐
│    STAGE 3: PODCAST GENERATION (KimiK2 via OpenRouter)      │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  Notion Content  →  Podcast Script Writer                   │
│                              ↓                              │
│                    Engaging Podcast Script                   │
│                              ↓                              │
│                      Audio Producer                          │
│                    (via Eleven Labs)                         │
│                              ↓                              │
│                  🎙️ MP3 Audio File                          │
│                  (podcast_audio/)                            │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## 🎯 Why This Architecture?

### **OpenAI GPT-4o for Analysis**
- ✅ Excellent at document analysis and retrieval
- ✅ Strong performance with financial data
- ✅ Works seamlessly with OpenAI embeddings
- ✅ Fast and reliable for knowledge base queries

### **KimiK2 (via OpenRouter) for Synthesis & Content Creation**
- ✅ Superior at creative writing and narrative generation
- ✅ Excellent at transforming technical content to accessible format
- ✅ Available via OpenRouter with stable access
- ✅ Great at maintaining context across sections
- ✅ Strong performance in content formatting

---

## 📁 Configuration Files

### Environment Variables Required

```bash
# OpenAI (for analysis, embeddings, retrieval)
OPENAI_API_KEY=sk-proj-...

# OpenRouter (for DeepSeek/KimiK2)
OPENROUTER_API_KEY=sk-or-v1-...

# Notion (for transcript saving)
NOTION_API_KEY=ntn_...
NOTION_PAGE_ID=2a2f4fd993ce801aa971cb00c5eef6a8

# Eleven Labs (for audio generation)
ELEVEN_LABS_API_KEY=sk_...
ELEVEN_LABS_VOICE_ID=JBFqnCBsd6RMkjVDRZzb  # Optional
```

---

## 🚀 Usage

```bash
python podcast_creation_workflow.py
```

**Interactive Menu:**
1. Investor Presentations only (OpenAI analysis)
2. Brokerage Reports only (OpenAI analysis)
3. Both (Comprehensive analysis with OpenAI)
4. Exit

**Then:** KimiK2 creates transcript → Notion → Podcast → Audio

---

## 📊 Performance Expectations

| Stage | Model | Speed | Quality | Cost |
|-------|-------|-------|---------|------|
| Analysis | OpenAI GPT-4o | Fast | Excellent | Medium |
| Embeddings | OpenAI | Very Fast | Excellent | Low |
| Synthesis | KimiK2 (OpenRouter) | Medium | Excellent | Medium |
| Podcast Script | KimiK2 (OpenRouter) | Medium | Excellent | Medium |
| Audio | Eleven Labs | Fast | Excellent | Medium |

---

## ✅ Model Configuration Summary

**Analysis & Retrieval**: OpenAI GPT-4o (Direct)  
**Transcript Generation**: KimiK2 via OpenRouter (`openai/gpt-4o`)  
**Notion Formatting**: KimiK2 via OpenRouter (`openai/gpt-4o`)  
**Podcast Writing**: KimiK2 via OpenRouter (`openai/gpt-4o`)  
**Audio Production**: KimiK2 via OpenRouter + Eleven Labs

---

**Last Updated**: November 6, 2025  
**Status**: Production Ready ✅
