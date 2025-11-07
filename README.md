# Agno Cross-Platform Workflow

This project demonstrates how to build workflows in Agno that orchestrate agents across Notion, Linear, and Slack.

## Files

- **`agno_agent.py`** - Basic Agno agent with MCP server integration
- **`cross_platform_workflow.py`** - Sequential workflow across Notion, Linear, and Slack
- **`parallel_workflow.py`** - Parallel execution workflow for simultaneous updates
- **`.env.example`** - Template for environment variables

## Setup

### 1. Install Dependencies

```bash
pip install agno openai anthropic notion-client slack-sdk python-dotenv
```

Or with uv:

```bash
uv pip install agno openai anthropic notion-client slack-sdk python-dotenv
```

### 2. Configure Environment Variables

Copy `.env.example` to `.env` and fill in your API keys:

```bash
cp .env.example .env
```

#### Notion Setup:
1. Go to https://www.notion.so/my-integrations
2. Click "+ New integration"
3. Copy the "Internal Integration Token" (starts with `secret_`)
4. Add it to `.env` as `NOTION_API_KEY`
5. Share your database with the integration
6. Copy the database ID from the URL and add as `NOTION_DATABASE_ID`

#### Slack Setup:
1. Go to https://api.slack.com/apps
2. Create a new app or select existing
3. Go to "OAuth & Permissions"
4. Add bot token scopes: `chat:write`, `channels:read`
5. Install app to workspace
6. Copy "Bot User OAuth Token" (starts with `xoxb-`)
7. Add it to `.env` as `SLACK_BOT_TOKEN`

#### OpenAI Setup:
1. Get your API key from https://platform.openai.com/api-keys
2. Add it to `.env` as `OPENAI_API_KEY`

### 3. Load Environment Variables

```bash
# Windows PowerShell
Get-Content .env | ForEach-Object {
    if ($_ -match '^([^=]+)=(.*)$') {
        [Environment]::SetEnvironmentVariable($matches[1], $matches[2], 'Process')
    }
}
```

Or use python-dotenv (recommended):

```python
from dotenv import load_dotenv
load_dotenv()
```

## Running the Workflows

### Sequential Workflow (Notion → Linear → Slack)

```bash
python -m fastapi dev cross_platform_workflow.py
```

Or run directly:

```bash
python cross_platform_workflow.py
```

### Parallel Workflow (Notion + Linear simultaneously)

```bash
python -m fastapi dev parallel_workflow.py
```

Or run directly:

```bash
python parallel_workflow.py
```

### Basic Agno Agent

```bash
python -m fastapi dev agno_agent.py
```

## API Endpoints

Once running, visit:
- **API Documentation**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health
- **Workflow Endpoints**: http://localhost:8000/v1/workflows

## Workflow Patterns

### 1. Sequential Flow
Process data through each platform in order:
```
Input → Notion → Linear → Slack → Output
```

### 2. Parallel Execution
Update multiple platforms simultaneously:
```
Input → [Notion + Linear] → Output
```

### 3. Conditional Logic
Route based on task priority or type (customize in your workflow).

## Connecting to Agno OS

1. Go to https://os.agno.com
2. Sign in to your account
3. Click "Add new OS"
4. Select "Local"
5. Enter `http://localhost:8000`
6. Give it a name like "Development OS"
7. Click "Connect"

## Troubleshooting

### FastAPI command not found
Use: `python -m fastapi dev <filename>.py`

### Missing API keys
Ensure all required environment variables are set in `.env`

### Notion integration not working
Make sure you've shared your database with the integration

### Slack notifications failing
Verify bot has correct permissions and channel access

## Next Steps

- Add error handling and retries
- Implement conditional routing based on task priority
- Add more integrations (GitHub, Jira, etc.)
- Create custom tools for specific workflows
- Deploy to production with proper authentication
