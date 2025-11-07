# 🚀 Workflow Execution Guide

Quick reference for running and testing your Agno workflows with Kimi K2.

---

## Available Workflows

### 1. 📋 Product Manager Workflow (`pm_test_workflow.py`)
**Purpose**: End-to-end product development planning  
**Agents**: Product Manager → Technical Lead → Engineering Manager  
**Best For**: Feature planning, PRD creation, sprint planning

**Run Command**:
```bash
python pm_test_workflow.py
```

**Use Cases**:
- New feature planning
- Technical specification generation
- Sprint task breakdown
- Stakeholder documentation

---

### 2. 🔄 Cross-Platform Workflow (`cross_platform_workflow.py`)
**Purpose**: Sync data across Notion, Linear, and Slack  
**Agents**: Notion Manager → Linear Task Manager → Slack Notifier  
**Best For**: Multi-platform task management

**Run Command**:
```bash
python -m fastapi dev cross_platform_workflow.py
```

**API Access**: http://localhost:8000/docs

**Use Cases**:
- Create tasks in Notion and Linear simultaneously
- Automated team notifications
- Cross-platform data synchronization

---

### 3. ⚡ Parallel Workflow (`parallel_workflow.py`)
**Purpose**: Update multiple platforms simultaneously  
**Agents**: Notion Manager + Linear Task Manager (parallel)  
**Best For**: High-speed multi-platform updates

**Run Command**:
```bash
python -m fastapi dev parallel_workflow.py
```

**API Access**: http://localhost:8000/docs

**Use Cases**:
- Bulk task creation
- Simultaneous platform updates
- High-throughput operations

---

### 4. 🤖 Basic Agno Agent (`agno_agent.py`)
**Purpose**: Simple agent with MCP server integration  
**Agent**: Agno Agent with database and MCP tools  
**Best For**: Learning and experimentation

**Run Command**:
```bash
python -m fastapi dev agno_agent.py
```

**API Access**: http://localhost:8000/docs

---

## Quick Start Commands

### Start a Workflow Server
```bash
# Start the FastAPI server
python -m fastapi dev <workflow_file>.py

# Access API docs
# Open: http://localhost:8000/docs
```

### Run a Workflow Directly
```bash
# Execute workflow and see output in terminal
python <workflow_file>.py
```

### Stop a Running Server
```
Press Ctrl+C in the terminal
```

---

## Testing Scenarios

### As a Product Manager

**Scenario 1: New Feature Planning**
```bash
python pm_test_workflow.py
```
Modify the feature request in the file to test different scenarios.

**Example Prompts**:
- "Plan a mobile app redesign with focus on user retention"
- "Create specifications for a real-time collaboration feature"
- "Design a premium subscription tier with new features"

---

### As a Engineering Manager

**Scenario 2: Sprint Planning**
Edit `pm_test_workflow.py` and change the prompt to:
```python
pm_workflow.print_response(
    """
    We have a 2-week sprint starting Monday. Break down these features:
    1. User profile page redesign
    2. Email notification system
    3. API rate limiting
    
    Team: 3 engineers (1 senior, 2 mid-level)
    Constraints: One engineer on-call rotation
    """,
    markdown=True,
    stream=True
)
```

---

### As a Technical Lead

**Scenario 3: Architecture Review**
```python
pm_workflow.print_response(
    """
    Review our current architecture and propose improvements:
    - Monolithic Node.js app
    - PostgreSQL database
    - 100K daily active users
    - Response time: 800ms avg
    
    Goal: Scale to 1M users, reduce latency to <200ms
    """,
    markdown=True,
    stream=True
)
```

---

## Customization Guide

### Change the AI Model

Edit any workflow file and modify:
```python
# Current (Kimi K2)
model=OpenAIChat(id="moonshotai/kimi-k2")

# Alternative models via OpenRouter
model=OpenAIChat(id="anthropic/claude-3.5-sonnet")
model=OpenAIChat(id="openai/gpt-4-turbo")
model=OpenAIChat(id="google/gemini-pro-1.5")
```

### Customize Agent Instructions

```python
agent = Agent(
    name="Your Agent Name",
    model=OpenAIChat(id="moonshotai/kimi-k2"),
    instructions=[
        "Your custom instruction 1",
        "Your custom instruction 2",
        "Your custom instruction 3",
    ],
    markdown=True,
)
```

### Add New Workflow Steps

```python
# Create a new agent
new_agent = Agent(
    name="QA Engineer",
    model=OpenAIChat(id="moonshotai/kimi-k2"),
    instructions=["Create test plans and test cases"],
    markdown=True,
)

# Create a step
qa_step = Step(
    name="QA Planning",
    agent=new_agent,
    description="Generate test plan"
)

# Add to workflow
workflow = Workflow(
    name="extended-workflow",
    steps=[
        product_step,
        tech_spec_step,
        task_planning_step,
        qa_step,  # Your new step
        summary_step
    ]
)
```

---

## Monitoring & Debugging

### View Execution Logs
```bash
# Run with verbose output
python pm_test_workflow.py 2>&1 | tee workflow.log
```

### Check API Status
```bash
# When running as FastAPI server
curl http://localhost:8000/health
```

### Monitor Token Usage
Check OpenRouter dashboard: https://openrouter.ai/activity

---

## Troubleshooting

### Issue: "OPENROUTER_API_KEY not found"
**Solution**: Ensure `.env` file exists and contains:
```bash
OPENROUTER_API_KEY=sk-or-v1-...
```

### Issue: "Model not found"
**Solution**: Verify model ID format:
```python
# Correct
model=OpenAIChat(id="moonshotai/kimi-k2")

# Incorrect
model=OpenAIChat(id="moonshot/kimi-k2")  # Missing 'ai'
```

### Issue: Notion API errors
**Solution**: 
1. Check database ID is correct
2. Verify Notion integration has access
3. Ensure database properties match agent expectations

### Issue: Slow execution
**Solution**:
- Use parallel workflows for independent tasks
- Consider using faster models for simple tasks
- Check network latency to APIs

---

## Performance Tips

### 1. Use Streaming for Long Outputs
```python
workflow.print_response(
    "Your prompt",
    markdown=True,
    stream=True  # Enable streaming
)
```

### 2. Parallel Execution
Use `Parallel()` for independent tasks:
```python
parallel_steps = Parallel(
    step1,
    step2,
    name="ParallelExecution"
)
```

### 3. Optimize Prompts
- Be specific and concise
- Provide clear context
- Use structured formats

---

## Production Checklist

Before deploying to production:

- [ ] Environment variables secured (use secrets manager)
- [ ] API rate limits configured
- [ ] Error handling and retries implemented
- [ ] Monitoring and alerting set up
- [ ] Cost tracking enabled
- [ ] User authentication added
- [ ] Logging configured
- [ ] Backup and recovery tested
- [ ] Documentation updated
- [ ] Team trained on usage

---

## Cost Optimization

### Model Selection Strategy

**For Simple Tasks** (summaries, formatting):
```python
model=OpenAIChat(id="openai/gpt-3.5-turbo")  # Cheaper
```

**For Complex Tasks** (planning, architecture):
```python
model=OpenAIChat(id="moonshotai/kimi-k2")  # Better quality
```

**For Critical Tasks** (production code, security):
```python
model=OpenAIChat(id="anthropic/claude-3.5-sonnet")  # Highest quality
```

### Estimated Costs (via OpenRouter)

| Model | Input ($/1M tokens) | Output ($/1M tokens) | Best For |
|-------|---------------------|----------------------|----------|
| Kimi K2 | $0.60 | $2.40 | General PM tasks |
| GPT-4 Turbo | $10.00 | $30.00 | Complex reasoning |
| Claude 3.5 | $3.00 | $15.00 | Long documents |
| GPT-3.5 | $0.50 | $1.50 | Simple tasks |

---

## Support & Resources

- **Agno Documentation**: https://docs.agno.com
- **OpenRouter Dashboard**: https://openrouter.ai/activity
- **Notion API Docs**: https://developers.notion.com
- **Linear API Docs**: https://developers.linear.app
- **Slack API Docs**: https://api.slack.com

---

**Last Updated**: November 5, 2025  
**Version**: 1.0  
**Maintained By**: Your Team
