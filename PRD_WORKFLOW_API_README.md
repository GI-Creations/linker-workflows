# PRD Automation Workflow API

FastAPI wrapper for the PRD Automation Workflow that generates comprehensive Product Requirements Documents and Linear tickets from feature requests.

## 🎯 Features

- **900-word PRD Generation**: Uses Kimi K2 AI to create detailed PRDs
- **12 Linear Tickets**: Automatically generates exactly 12 tickets with business value explanations
- **Notion Integration**: Auto-saves PRDs to Notion databases
- **Slack Notifications**: Sends summaries to Slack channels
- **Human-in-the-Loop**: Supports pausing for user input when needed
- **RESTful API**: Simple HTTP endpoints with polling for progress
- **Structured or Free-form Input**: Accept either format

## 🚀 Quick Start

### 1. Start the API Server

```bash
python prd_workflow_api.py
```

Server will start at `http://localhost:8002`
- API Docs: http://localhost:8002/docs
- Health Check: http://localhost:8002/health

### 2. Make a Request

```python
import requests

# Start workflow
response = requests.post("http://localhost:8002/api/prd/generate", json={
    "feature_request": "Your detailed feature description...",
    "slack_channel": "#product-team",
    "auto_mode": True
})

run_id = response.json()["run_id"]

# Poll for status
import time
while True:
    status = requests.get(f"http://localhost:8002/api/prd/status/{run_id}").json()

    if status["status"] == "completed":
        # Get final result
        result = requests.get(f"http://localhost:8002/api/prd/result/{run_id}").json()
        print(f"PRD: {result['prd']['feature_name']}")
        print(f"Tickets: {result['tickets_created']}")
        break

    time.sleep(3)  # Poll every 3 seconds
```

### 3. Run Example Client

```bash
python prd_api_example_client.py
```

## 📚 API Endpoints

### POST `/api/prd/generate`
Start PRD generation workflow with free-form text

**Request Body:**
```json
{
  "feature_request": "Detailed feature description with context, goals, requirements...",
  "slack_channel": "#general",
  "notion_db_id": "optional-notion-db-id",
  "auto_mode": true
}
```

**Response:**
```json
{
  "run_id": "uuid-here",
  "status": "started",
  "message": "PRD workflow started...",
  "poll_endpoint": "/api/prd/status/{run_id}",
  "result_endpoint": "/api/prd/result/{run_id}"
}
```

### POST `/api/prd/generate/structured`
Start PRD generation with structured input

**Request Body:**
```json
{
  "title": "Feature Name",
  "context": "Background and current situation",
  "business_goals": ["Goal 1", "Goal 2"],
  "key_requirements": ["Requirement 1", "Requirement 2"],
  "constraints": ["Constraint 1"],
  "target_users": ["User Type 1"],
  "slack_channel": "#general",
  "auto_mode": true
}
```

### GET `/api/prd/status/{run_id}`
Get current workflow status and progress

**Response:**
```json
{
  "run_id": "uuid",
  "status": "running",
  "progress_percent": 45,
  "current_step": "Generating PRD",
  "step_details": "Generating 900-word PRD with Kimi K2...",
  "needs_input": false,
  "started_at": "2025-01-09T10:30:00",
  "estimated_completion": "2025-01-09T10:35:00"
}
```

**Status Values:**
- `pending`: Workflow queued
- `running`: Workflow executing
- `needs_input`: Waiting for user input
- `completed`: Finished successfully
- `failed`: Encountered an error

### GET `/api/prd/result/{run_id}`
Get final workflow results (only when completed)

**Response:**
```json
{
  "run_id": "uuid",
  "status": "completed",
  "started_at": "2025-01-09T10:30:00",
  "completed_at": "2025-01-09T10:35:00",
  "duration_seconds": 300.5,
  "prd": {
    "content": "# Feature Name\n\n## Executive Summary...",
    "word_count": 912,
    "notion_page_id": "abc123",
    "notion_page_url": "https://notion.so/...",
    "feature_name": "Real-time Collaboration Editor",
    "sections": ["Executive Summary", "Problem Statement", ...]
  },
  "tickets": [
    {
      "ticket_id": "ENG-123",
      "title": "Build Real-time WebSocket Infrastructure",
      "description": "Implement scalable WebSocket...",
      "why": "Establishes foundation for collaboration...",
      "user_story": "As a user, I want...",
      "acceptance_criteria": ["Criterion 1", "Criterion 2"],
      "technical_notes": "Use Socket.io with Redis...",
      "priority": "Critical",
      "priority_icon": "🔴",
      "story_points": 8,
      "category": "Infrastructure",
      "labels": ["feature", "backend"],
      "dependencies": [],
      "url": "https://linear.app/..."
    }
  ],
  "notifications": {
    "slack_channel": "#product-team",
    "message_sent": true,
    "tickets_notified": 12
  },
  "tickets_created": 12,
  "tickets_by_priority": {
    "Critical": 3,
    "High": 4,
    "Medium": 3,
    "Low": 2
  },
  "tickets_by_category": {
    "Frontend": 4,
    "Backend": 5,
    "Infrastructure": 3
  }
}
```

### POST `/api/prd/{run_id}/input`
Submit user input to resume paused workflow

**Request Body:**
```json
{
  "input_value": "User's response here"
}
```

**Response:**
```json
{
  "status": "resumed",
  "message": "Workflow resumed with user input",
  "run_id": "uuid"
}
```

### GET `/api/prd/runs`
List all workflow runs

### DELETE `/api/prd/runs/{run_id}`
Delete a workflow run from history

### GET `/health`
Health check endpoint

## 🔄 Workflow Flow

```
1. Client POSTs to /api/prd/generate
   ↓
2. API returns run_id immediately
   ↓
3. Client polls /api/prd/status/{run_id} every 2-5 seconds
   ↓
4. If status == "needs_input":
   - User provides input
   - Client POSTs to /api/prd/{run_id}/input
   - Workflow resumes
   ↓
5. When status == "completed":
   - Client GETs /api/prd/result/{run_id}
   - Receives full PRD and tickets
```

## 📊 Input Models

### PRDWorkflowRequest
```python
{
  "feature_request": str,      # Min 50 chars, detailed description
  "notion_db_id": str | None,  # Optional, auto-detected if not provided
  "slack_channel": str,        # Default: "#general"
  "linear_team_id": str | None,# Optional
  "auto_mode": bool            # Default: True (no input prompts)
}
```

### PRDFeatureRequestStructured
```python
{
  "title": str,                # Max 200 chars
  "context": str,              # Background information
  "business_goals": list[str], # 1-10 goals
  "key_requirements": list[str], # At least 1 requirement
  "constraints": list[str],    # Optional
  "target_users": list[str],   # Optional
  "success_metrics": list[str] | None, # Optional
  "notion_db_id": str | None,
  "slack_channel": str,
  "auto_mode": bool
}
```

## 🎯 Output Models

### PRDDocumentOutput
- `content`: Full PRD markdown (900 words)
- `word_count`: Actual word count
- `notion_page_id`: Notion page ID
- `notion_page_url`: Direct link to Notion
- `feature_name`: Extracted feature name
- `sections`: List of section headers

### LinearTicketOutput
- `ticket_id`: Linear ticket identifier (e.g., "ENG-123")
- `title`: Descriptive ticket title
- `description`: Full description (~100-150 words)
- `why`: Business value explanation (2-3 sentences)
- `user_story`: "As a... I want... so that..."
- `acceptance_criteria`: List of measurable criteria
- `technical_notes`: Implementation guidance
- `priority`: Critical/High/Medium/Low
- `priority_icon`: 🔴/🟠/🟡/🔵
- `story_points`: Fibonacci points (1,2,3,5,8,13)
- `category`: Frontend/Backend/Infrastructure/etc
- `labels`: Array of labels
- `dependencies`: Dependent ticket titles
- `url`: Direct Linear URL

### NotificationSummary
- `slack_channel`: Channel name
- `message_sent`: Boolean
- `tickets_notified`: Count
- `error`: Error message if failed

## 💡 Usage Examples

### Example 1: Simple Free-form Request

```python
import requests
import time

response = requests.post("http://localhost:8002/api/prd/generate", json={
    "feature_request": """
    AI-Powered Search Engine

    Context: Our search uses basic keyword matching. Users struggle to find relevant results.

    Goals:
    - Improve search relevance by 80%
    - Reduce time-to-find by 50%

    Requirements:
    1. Semantic search using embeddings
    2. Natural language understanding
    3. Real-time suggestions
    4. Search analytics

    Constraints:
    - Response time < 200ms
    - Support 10M+ documents
    """,
    "slack_channel": "#ai-team"
})

run_id = response.json()["run_id"]

# Wait for completion
while True:
    status = requests.get(f"http://localhost:8002/api/prd/status/{run_id}").json()
    print(f"Progress: {status['progress_percent']}%")

    if status["status"] == "completed":
        result = requests.get(f"http://localhost:8002/api/prd/result/{run_id}").json()
        print(f"\n✅ Generated {result['tickets_created']} tickets!")
        break

    time.sleep(3)
```

### Example 2: Structured Request

```python
response = requests.post("http://localhost:8002/api/prd/generate/structured", json={
    "title": "Payment Gateway Integration",
    "context": "Need to add payment processing for subscriptions",
    "business_goals": [
        "Enable monetization",
        "Support multiple payment methods",
        "Reduce payment failures by 90%"
    ],
    "key_requirements": [
        "Stripe integration",
        "Subscription management",
        "Invoice generation",
        "Payment retry logic"
    ],
    "constraints": [
        "PCI compliance required",
        "Support 50+ currencies"
    ],
    "target_users": [
        "Premium subscribers",
        "Enterprise customers"
    ],
    "slack_channel": "#payments"
})
```

### Example 3: Using the Client Library

```python
from prd_api_example_client import PRDWorkflowClient

client = PRDWorkflowClient()

# Start workflow
response = client.generate_prd(
    feature_request="Your feature description...",
    slack_channel="#product"
)

# Wait for completion with automatic polling
result = client.wait_for_completion(
    run_id=response["run_id"],
    poll_interval=3,
    verbose=True
)

# Access results
print(f"PRD: {result['prd']['feature_name']}")
print(f"Tickets: {result['tickets_created']}")
for ticket in result['tickets']:
    print(f"- {ticket['ticket_id']}: {ticket['title']}")
```

## 🔧 Configuration

### Environment Variables

```bash
# Required
OPENROUTER_API_KEY=your_openrouter_key
NOTION_API_KEY=your_notion_key
LINEAR_API_KEY=your_linear_key
LINEAR_TEAM_ID=your_team_id
SLACK_BOT_TOKEN=your_slack_token

# Optional
WORKFLOW_AUTO_MODE=1  # Enable auto mode by default
```

### API Server Configuration

Edit `prd_workflow_api.py`:
- **Port**: Default 8002 (change in `uvicorn.run()`)
- **CORS**: Add allowed origins in `CORSMiddleware`
- **Timeout**: Workflow timeout is 600 seconds (10 minutes)

## 🐛 Error Handling

### Common Errors

**404 - Workflow run not found**
- Run ID doesn't exist
- Solution: Check the run_id is correct

**400 - Workflow not finished yet**
- Trying to get results before completion
- Solution: Poll `/status/{run_id}` until status is "completed"

**400 - Workflow is not waiting for input**
- Trying to submit input when not needed
- Solution: Only submit input when status is "needs_input"

**500 - Workflow execution failed**
- Internal error during workflow
- Solution: Check execution_log in the result for details

### Checking Logs

API logs are printed to console showing:
- Workflow start/completion
- Progress updates
- User input requests
- Errors and warnings

## 📦 Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                        Client                               │
│  (Browser, Python script, CI/CD pipeline, etc.)            │
└───────────────────────────┬─────────────────────────────────┘
                            │ HTTP REST API
┌───────────────────────────▼─────────────────────────────────┐
│                   prd_workflow_api.py                       │
│  • FastAPI endpoints                                        │
│  • Request validation (Pydantic)                            │
│  • Background task execution                                │
│  • Progress tracking                                        │
│  • Output parsing                                           │
└───────────────────────────┬─────────────────────────────────┘
                            │ Subprocess execution
┌───────────────────────────▼─────────────────────────────────┐
│              prd_automation_workflow.py                     │
│  • Agno workflow engine                                     │
│  • Step 1: Generate PRD (Kimi K2 AI)                       │
│  • Step 2: Generate 12 tickets                             │
│  • Step 3: Create Linear tickets + Slack notification      │
└───────────────────────────┬─────────────────────────────────┘
                            │ Uses
┌───────────────────────────▼─────────────────────────────────┐
│               human_input_handler.py                        │
│  • Human-in-the-loop functionality                          │
│  • File-based signaling for input requests                 │
│  • Auto-mode with smart defaults                           │
└─────────────────────────────────────────────────────────────┘
```

## 🚦 Status Flow

```
pending → running → needs_input → running → completed
                        ↓
                     (failed)
```

## 🎉 Benefits of FastAPI Wrapper

1. **Non-blocking**: API doesn't block while workflow executes
2. **Scalable**: Can handle multiple concurrent workflows
3. **Monitorable**: Real-time progress tracking via polling
4. **Flexible**: Supports both sync and async patterns
5. **Type-safe**: Pydantic models ensure valid inputs/outputs
6. **Well-documented**: Auto-generated OpenAPI docs at `/docs`
7. **Human-in-the-loop**: Pause workflow for user input when needed

## 📝 Notes

- Workflows run in subprocess for isolation
- Results stored in-memory (use Redis/DB for production)
- Auto-mode bypasses input prompts with smart defaults
- Notion database auto-detected if not provided
- UTF-8 encoding handled for emojis in output

## 🔗 Related Files

- `prd_automation_workflow.py` - Core workflow implementation
- `prd_workflow_api.py` - This FastAPI wrapper
- `prd_api_example_client.py` - Example client usage
- `human_input_handler.py` - Human-in-the-loop handler
- `backend/workflow_api.py` - General workflow API (other workflows)

## 📄 License

Part of the Linker Workflows system.
