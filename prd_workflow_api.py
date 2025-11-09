#!/usr/bin/env python3
"""
FastAPI Wrapper for PRD Automation Workflow
Provides HTTP endpoints to trigger and monitor PRD generation workflow
Supports human-in-the-loop functionality through polling
"""

from fastapi import FastAPI, BackgroundTasks, HTTPException, WebSocket
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime
from pathlib import Path
from enum import Enum
import asyncio
import json
import uuid
import os
import sys
import re
import subprocess
import time

# Add parent directory to path for imports
sys.path.append(str(Path(__file__).parent))

# Import from PRD workflow
from prd_automation_workflow import (
    create_prd_and_save_to_notion,
    create_linear_tickets_and_notify,
    ticket_agent,
    find_notion_database
)

# Import human input handler
from human_input_handler import HumanInputHandler

# ============================================================================
# FASTAPI APP SETUP
# ============================================================================

app = FastAPI(
    title="PRD Automation Workflow API",
    description="Generate comprehensive PRDs and Linear tickets from feature requests",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000", "*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ============================================================================
# PYDANTIC MODELS - INPUT
# ============================================================================

class PRDWorkflowRequest(BaseModel):
    """Request to generate PRD and tickets"""
    feature_request: str = Field(
        ...,
        description="Detailed feature description including context, goals, requirements, and constraints",
        min_length=50,
        example="""Real-time Collaboration Editor

Context:
Our document editing tool currently only supports single-user editing.
Users are requesting real-time collaboration similar to Google Docs.

Business Goals:
- Increase user engagement by 50%
- Enable team collaboration features
- Compete with Google Docs and Notion

Key Requirements:
1. Multiple users can edit simultaneously
2. See other users' cursors and selections
3. Real-time sync (< 100ms latency)
4. Conflict resolution for simultaneous edits
5. Presence indicators (who's online)
6. Comments and suggestions
7. Version history
8. Offline mode with sync when back online

Constraints:
- Must work with existing document format
- Support up to 50 concurrent users per document
- Mobile app support required"""
    )
    notion_db_id: Optional[str] = Field(
        None,
        description="Notion database ID. Auto-detected if not provided"
    )
    slack_channel: str = Field(
        default="#general",
        description="Slack channel for notifications"
    )
    linear_team_id: Optional[str] = Field(
        None,
        description="Linear team ID for ticket creation"
    )
    auto_mode: bool = Field(
        default=True,
        description="Run in auto mode (no human input prompts)"
    )


class PRDFeatureRequestStructured(BaseModel):
    """Structured feature request format"""
    title: str = Field(..., max_length=200, example="Real-time Collaboration Editor")
    context: str = Field(..., description="Background and current situation")
    business_goals: List[str] = Field(..., min_items=1, max_items=10)
    key_requirements: List[str] = Field(..., min_items=1)
    constraints: List[str] = Field(default=[])
    target_users: List[str] = Field(default=[])
    success_metrics: Optional[List[str]] = None
    notion_db_id: Optional[str] = None
    slack_channel: str = "#general"
    auto_mode: bool = True

    def to_markdown(self) -> str:
        """Convert to markdown format for workflow"""
        md = f"""# {self.title}

## Context
{self.context}

## Business Goals
{chr(10).join(f"- {goal}" for goal in self.business_goals)}

## Key Requirements
{chr(10).join(f"{i+1}. {req}" for i, req in enumerate(self.key_requirements))}

## Constraints
{chr(10).join(f"- {c}" for c in self.constraints) if self.constraints else "None specified"}

## Target Users
{chr(10).join(f"- {u}" for u in self.target_users) if self.target_users else "General users"}
"""
        if self.success_metrics:
            md += f"\n## Success Metrics\n"
            md += chr(10).join(f"- {m}" for m in self.success_metrics)

        return md

    def to_workflow_request(self) -> PRDWorkflowRequest:
        """Convert to PRDWorkflowRequest"""
        return PRDWorkflowRequest(
            feature_request=self.to_markdown(),
            notion_db_id=self.notion_db_id,
            slack_channel=self.slack_channel,
            auto_mode=self.auto_mode
        )


class HumanInputResponse(BaseModel):
    """User's response to workflow prompt"""
    input_value: str = Field(..., description="User's input value")
    input_type: str = Field(default="text", description="Type of input: text, choice, file_path, etc.")


# ============================================================================
# PYDANTIC MODELS - OUTPUT
# ============================================================================

class LinearTicketOutput(BaseModel):
    """Linear ticket details"""
    ticket_id: str = Field(..., example="ENG-123")
    title: str
    description: str
    why: str = Field(..., description="Business value explanation")
    user_story: Optional[str] = None
    acceptance_criteria: List[str] = []
    technical_notes: Optional[str] = None
    priority: str = Field(..., example="Critical")  # Critical, High, Medium, Low
    priority_icon: str = Field(..., example="🔴")  # 🔴, 🟠, 🟡, 🔵
    story_points: int
    category: str = Field(..., example="Backend")  # Frontend, Backend, Infrastructure, etc.
    labels: List[str] = []
    dependencies: List[str] = []
    url: str


class PRDDocumentOutput(BaseModel):
    """PRD document details"""
    content: str = Field(..., description="Full PRD content in markdown")
    word_count: int
    notion_page_id: Optional[str] = None
    notion_page_url: Optional[str] = None
    feature_name: str
    sections: List[str] = []


class NotificationSummary(BaseModel):
    """Notification delivery summary"""
    slack_channel: str
    message_sent: bool
    timestamp: Optional[str] = None
    tickets_notified: int = 0
    error: Optional[str] = None


class PRDWorkflowOutput(BaseModel):
    """Complete PRD workflow output"""
    run_id: str
    status: str  # completed, failed, needs_input
    started_at: datetime
    completed_at: Optional[datetime] = None
    duration_seconds: Optional[float] = None

    # Step outputs
    prd: Optional[PRDDocumentOutput] = None
    tickets: List[LinearTicketOutput] = []
    notifications: Optional[NotificationSummary] = None

    # Execution details
    execution_log: List[str] = []
    error: Optional[str] = None

    # Summary statistics
    tickets_created: int = 0
    tickets_by_priority: Dict[str, int] = {}
    tickets_by_category: Dict[str, int] = {}


class PRDWorkflowProgress(BaseModel):
    """Real-time progress update"""
    run_id: str
    status: str  # pending, running, completed, failed, needs_input
    progress_percent: int = Field(..., ge=0, le=100)
    current_step: Optional[str] = None
    step_details: Optional[str] = None

    # Human input request
    needs_input: bool = False
    input_prompt: Optional[str] = None
    input_type: Optional[str] = None
    input_options: Optional[List[str]] = None
    input_default: Optional[str] = None

    # Timing
    started_at: datetime
    estimated_completion: Optional[datetime] = None


# ============================================================================
# IN-MEMORY STORAGE
# ============================================================================

class WorkflowRun:
    """Internal workflow run tracking"""
    def __init__(self, run_id: str, request: PRDWorkflowRequest):
        self.run_id = run_id
        self.request = request
        self.status = "pending"
        self.progress = 0
        self.current_step = None
        self.execution_log: List[str] = []
        self.started_at = datetime.now()
        self.completed_at: Optional[datetime] = None
        self.error: Optional[str] = None
        self.result: Optional[Dict[str, Any]] = None

        # Human input tracking
        self.needs_input = False
        self.input_prompt: Optional[str] = None
        self.input_type: Optional[str] = None
        self.input_options: Optional[List[str]] = None
        self.input_default: Optional[str] = None

        # Parsed outputs
        self.prd_content: Optional[str] = None
        self.prd_word_count: int = 0
        self.notion_url: Optional[str] = None
        self.notion_page_id: Optional[str] = None
        self.feature_name: str = "Feature"
        self.tickets: List[Dict[str, Any]] = []


workflow_runs: Dict[str, WorkflowRun] = {}

# ============================================================================
# WORKFLOW EXECUTION
# ============================================================================

async def execute_prd_workflow(run_id: str, request: PRDWorkflowRequest):
    """Execute PRD workflow in background with output parsing"""

    run = workflow_runs[run_id]

    try:
        run.status = "running"
        run.progress = 5
        run.execution_log.append("🚀 Starting PRD automation workflow...")

        # Prepare environment
        env = os.environ.copy()
        env['WORKFLOW_RUN_ID'] = run_id
        env['WORKFLOW_AUTO_MODE'] = '1' if request.auto_mode else '0'
        env['PYTHONIOENCODING'] = 'utf-8'
        env['PYTHONUTF8'] = '1'

        # Create input file for workflow (for human input handler to pick up)
        input_file = Path(f"tmp/prd_workflow_input_{run_id}.json")
        input_file.parent.mkdir(exist_ok=True, parents=True)

        input_data = {
            "feature_request": request.feature_request,
            "notion_db_id": request.notion_db_id or "auto",
            "slack_channel": request.slack_channel,
            "linear_team_id": request.linear_team_id,
            "run_id": run_id
        }

        with open(input_file, 'w') as f:
            json.dump(input_data, f)

        run.progress = 10
        run.execution_log.append("📝 Configuration prepared")

        # Execute workflow script
        project_root = Path(__file__).parent
        workflow_script = project_root / "prd_automation_workflow.py"

        if not workflow_script.exists():
            raise FileNotFoundError(f"Workflow script not found: {workflow_script}")

        run.execution_log.append(f"▶️  Executing workflow: {workflow_script.name}")
        run.progress = 15

        # Start subprocess with pipe inputs (to handle any input() prompts)
        process = subprocess.Popen(
            ["python", str(workflow_script)],
            cwd=str(project_root),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            stdin=subprocess.PIPE,
            env=env,
            text=True,
            bufsize=1,
            encoding='utf-8',
            errors='replace'
        )

        run.execution_log.append(f"⚙️  Process started (PID: {process.pid})")
        run.progress = 20

        # Provide default inputs for any input() prompts (newlines)
        default_inputs = "\n" * 20

        # Communicate with timeout
        try:
            stdout, stderr = process.communicate(input=default_inputs, timeout=600)  # 10 min timeout
        except subprocess.TimeoutExpired:
            process.kill()
            raise Exception("Workflow execution timed out after 10 minutes")

        # Parse stdout line by line
        if stdout:
            lines = stdout.split('\n')
            for line in lines:
                line = line.strip()
                if not line:
                    continue

                run.execution_log.append(line)

                # Check for human input requests
                if "HUMAN_INPUT_REQUIRED:" in line:
                    prompt = line.split("HUMAN_INPUT_REQUIRED:", 1)[1].strip()
                    run.status = "needs_input"
                    run.needs_input = True
                    run.input_prompt = prompt
                    run.input_type = "text"
                    run.execution_log.append(f"⏸️  Workflow paused - waiting for user input")
                    return  # Pause execution, wait for user input via API

                # Parse progress indicators
                if "Generating 900-word PRD" in line:
                    run.progress = 30
                    run.current_step = "Generating PRD"
                elif "PRD word count:" in line:
                    match = re.search(r'(\d+)\s+words', line)
                    if match:
                        run.prd_word_count = int(match.group(1))
                    run.progress = 40
                elif "Saving PRD to Notion" in line:
                    run.progress = 45
                    run.current_step = "Saving to Notion"
                elif "Notion Page URL:" in line:
                    url = line.split(":", 1)[1].strip()
                    run.notion_url = url
                    # Extract page ID from URL
                    page_id_match = re.search(r'([a-f0-9]{32})', url)
                    if page_id_match:
                        run.notion_page_id = page_id_match.group(1)
                    run.progress = 50
                elif "Generate Exactly 12 Linear Tickets" in line:
                    run.progress = 60
                    run.current_step = "Generating Linear tickets"
                elif "Created Linear ticket" in line:
                    run.progress = min(run.progress + 2, 85)
                    # Parse ticket info
                    ticket_match = re.search(r'(\w+-\d+)\s+-\s+(.+)', line)
                    if ticket_match:
                        ticket_id = ticket_match.group(1)
                        ticket_title = ticket_match.group(2)
                        run.tickets.append({
                            "ticket_id": ticket_id,
                            "title": ticket_title
                        })
                elif "Slack notification sent" in line:
                    run.progress = 90
                    run.current_step = "Sending notifications"
                elif "PRD Automation Workflow Complete" in line or "workflow completed" in line.lower():
                    run.progress = 95
                    run.current_step = "Finalizing"

        # Check stderr for errors
        if stderr:
            error_lines = [l.strip() for l in stderr.split('\n') if l.strip()]
            if error_lines:
                run.execution_log.extend([f"⚠️  {l}" for l in error_lines])

        # Check exit code
        if process.returncode != 0:
            raise Exception(f"Workflow exited with code {process.returncode}\n{stderr}")

        # Parse final output
        run.progress = 98
        run.current_step = "Parsing results"

        # Extract PRD content
        prd_match = re.search(r'# .*?(?=\n---|\nStep 2|$)', stdout, re.DOTALL)
        if prd_match:
            run.prd_content = prd_match.group(0)

            # Extract feature name from PRD
            title_match = re.search(r'^#\s+(.+?)$', run.prd_content, re.MULTILINE)
            if title_match:
                run.feature_name = title_match.group(1).strip()

        # Try to extract ticket JSON from output
        tickets_json_match = re.search(r'```json\s*\n(\[.*?\])\s*\n```', stdout, re.DOTALL)
        if tickets_json_match:
            try:
                tickets_data = json.loads(tickets_json_match.group(1))
                run.tickets = tickets_data
            except json.JSONDecodeError:
                pass

        # Mark as completed
        run.status = "completed"
        run.progress = 100
        run.completed_at = datetime.now()
        run.current_step = "Completed"
        run.execution_log.append("✅ Workflow completed successfully!")

        # Build structured result
        run.result = build_workflow_result(run)

    except Exception as e:
        run.status = "failed"
        run.error = str(e)
        run.completed_at = datetime.now()
        run.execution_log.append(f"❌ Error: {str(e)}")


def build_workflow_result(run: WorkflowRun) -> Dict[str, Any]:
    """Build structured result from workflow run"""

    # Build PRD output
    prd = None
    if run.prd_content:
        sections = re.findall(r'^##\s+(.+?)$', run.prd_content, re.MULTILINE)
        prd = {
            "content": run.prd_content,
            "word_count": run.prd_word_count,
            "notion_page_id": run.notion_page_id,
            "notion_page_url": run.notion_url,
            "feature_name": run.feature_name,
            "sections": sections
        }

    # Build ticket outputs
    tickets = []
    for ticket_data in run.tickets:
        if isinstance(ticket_data, dict):
            tickets.append({
                "ticket_id": ticket_data.get("id", ticket_data.get("ticket_id", "UNKNOWN")),
                "title": ticket_data.get("title", ""),
                "description": ticket_data.get("description", ""),
                "why": ticket_data.get("why", ""),
                "user_story": ticket_data.get("user_story"),
                "acceptance_criteria": ticket_data.get("acceptance_criteria", []),
                "technical_notes": ticket_data.get("technical_notes"),
                "priority": ticket_data.get("priority", "Medium"),
                "priority_icon": ticket_data.get("priority_icon", "⚪"),
                "story_points": ticket_data.get("story_points", 3),
                "category": ticket_data.get("category", "General"),
                "labels": ticket_data.get("labels", []),
                "dependencies": ticket_data.get("dependencies", []),
                "url": ticket_data.get("url", "")
            })

    # Calculate statistics
    tickets_by_priority = {}
    tickets_by_category = {}

    for ticket in tickets:
        priority = ticket.get("priority", "Medium")
        category = ticket.get("category", "General")

        tickets_by_priority[priority] = tickets_by_priority.get(priority, 0) + 1
        tickets_by_category[category] = tickets_by_category.get(category, 0) + 1

    # Build notification summary
    notifications = {
        "slack_channel": run.request.slack_channel,
        "message_sent": any("Slack notification sent" in log for log in run.execution_log),
        "tickets_notified": len(tickets)
    }

    return {
        "prd": prd,
        "tickets": tickets,
        "notifications": notifications,
        "tickets_created": len(tickets),
        "tickets_by_priority": tickets_by_priority,
        "tickets_by_category": tickets_by_category
    }


# ============================================================================
# API ENDPOINTS
# ============================================================================

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "service": "PRD Automation Workflow API",
        "version": "1.0.0",
        "description": "Generate comprehensive PRDs and Linear tickets from feature requests",
        "endpoints": {
            "generate_prd": "POST /api/prd/generate",
            "generate_structured": "POST /api/prd/generate/structured",
            "check_status": "GET /api/prd/status/{run_id}",
            "get_result": "GET /api/prd/result/{run_id}",
            "submit_input": "POST /api/prd/{run_id}/input",
            "list_runs": "GET /api/prd/runs",
            "health": "GET /health"
        },
        "docs": "/docs"
    }


@app.post("/api/prd/generate", response_model=dict)
async def generate_prd(
    request: PRDWorkflowRequest,
    background_tasks: BackgroundTasks
):
    """
    Start PRD generation workflow

    Returns run_id immediately for polling status

    Flow:
    1. POST to this endpoint with feature request
    2. Poll GET /api/prd/status/{run_id} for progress
    3. When status == "completed", GET /api/prd/result/{run_id}
    """
    run_id = str(uuid.uuid4())

    print(f"\n{'='*70}")
    print(f"🚀 NEW PRD WORKFLOW REQUEST")
    print(f"{'='*70}")
    print(f"🆔 Run ID: {run_id}")
    print(f"📝 Feature: {request.feature_request[:100]}...")
    print(f"💬 Slack: {request.slack_channel}")
    print(f"🤖 Auto mode: {request.auto_mode}")
    print(f"⏰ Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*70}\n")

    # Initialize workflow run
    workflow_runs[run_id] = WorkflowRun(run_id, request)

    # Start execution in background
    background_tasks.add_task(execute_prd_workflow, run_id, request)

    return {
        "run_id": run_id,
        "status": "started",
        "message": "PRD workflow started. Use /api/prd/status/{run_id} to check progress",
        "poll_endpoint": f"/api/prd/status/{run_id}",
        "result_endpoint": f"/api/prd/result/{run_id}"
    }


@app.post("/api/prd/generate/structured", response_model=dict)
async def generate_prd_structured(
    request: PRDFeatureRequestStructured,
    background_tasks: BackgroundTasks
):
    """
    Generate PRD from structured feature request

    Alternative to free-form text, provide structured fields
    """
    # Convert to workflow request
    workflow_request = request.to_workflow_request()

    # Use main generation endpoint
    return await generate_prd(workflow_request, background_tasks)


@app.get("/api/prd/status/{run_id}", response_model=PRDWorkflowProgress)
async def get_prd_status(run_id: str):
    """
    Get current workflow status and progress

    Poll this endpoint every 2-5 seconds to track progress

    Status values:
    - pending: Workflow queued
    - running: Workflow executing
    - needs_input: Waiting for user input
    - completed: Workflow finished successfully
    - failed: Workflow encountered an error
    """
    if run_id not in workflow_runs:
        raise HTTPException(status_code=404, detail="Workflow run not found")

    run = workflow_runs[run_id]

    # Estimate completion time (rough estimate)
    estimated_completion = None
    if run.status == "running" and run.progress > 10:
        elapsed = (datetime.now() - run.started_at).total_seconds()
        estimated_total = (elapsed / run.progress) * 100
        estimated_remaining = estimated_total - elapsed
        estimated_completion = datetime.now().timestamp() + estimated_remaining
        estimated_completion = datetime.fromtimestamp(estimated_completion)

    return PRDWorkflowProgress(
        run_id=run_id,
        status=run.status,
        progress_percent=run.progress,
        current_step=run.current_step,
        step_details=run.execution_log[-1] if run.execution_log else None,
        needs_input=run.needs_input,
        input_prompt=run.input_prompt,
        input_type=run.input_type,
        input_options=run.input_options,
        input_default=run.input_default,
        started_at=run.started_at,
        estimated_completion=estimated_completion
    )


@app.get("/api/prd/result/{run_id}", response_model=PRDWorkflowOutput)
async def get_prd_result(run_id: str):
    """
    Get final workflow results

    Only available when status == "completed"
    Returns structured PRD, tickets, and execution details
    """
    if run_id not in workflow_runs:
        raise HTTPException(status_code=404, detail="Workflow run not found")

    run = workflow_runs[run_id]

    if run.status not in ["completed", "failed"]:
        raise HTTPException(
            status_code=400,
            detail=f"Workflow not finished yet. Status: {run.status}. Use /api/prd/status/{run_id} to check progress"
        )

    # Build structured output
    result = run.result or build_workflow_result(run)

    duration = None
    if run.completed_at:
        duration = (run.completed_at - run.started_at).total_seconds()

    return PRDWorkflowOutput(
        run_id=run_id,
        status=run.status,
        started_at=run.started_at,
        completed_at=run.completed_at,
        duration_seconds=duration,
        prd=PRDDocumentOutput(**result["prd"]) if result.get("prd") else None,
        tickets=[LinearTicketOutput(**t) for t in result.get("tickets", [])],
        notifications=NotificationSummary(**result["notifications"]) if result.get("notifications") else None,
        execution_log=run.execution_log,
        error=run.error,
        tickets_created=result.get("tickets_created", 0),
        tickets_by_priority=result.get("tickets_by_priority", {}),
        tickets_by_category=result.get("tickets_by_category", {})
    )


@app.post("/api/prd/{run_id}/input", response_model=dict)
async def submit_human_input(
    run_id: str,
    response: HumanInputResponse,
    background_tasks: BackgroundTasks
):
    """
    Submit user input to resume a paused workflow

    When workflow status == "needs_input", submit the user's response here
    """
    if run_id not in workflow_runs:
        raise HTTPException(status_code=404, detail="Workflow run not found")

    run = workflow_runs[run_id]

    if run.status != "needs_input":
        raise HTTPException(
            status_code=400,
            detail=f"Workflow is not waiting for input. Current status: {run.status}"
        )

    print(f"\n💬 USER INPUT RECEIVED")
    print(f"🆔 Run ID: {run_id[:8]}...")
    print(f"📝 Input: {response.input_value}")
    print(f"⏰ Time: {datetime.now().strftime('%H:%M:%S')}\n")

    # Save input to file for human input handler
    input_file = Path(f"tmp/workflow_input_{run_id}.json")
    input_file.parent.mkdir(exist_ok=True, parents=True)

    try:
        # Load existing request
        if input_file.exists():
            with open(input_file, 'r') as f:
                input_data = json.load(f)
        else:
            input_data = {}

        # Add user response
        input_data['response'] = response.input_value
        input_data['received_at'] = datetime.now().isoformat()

        # Save back
        with open(input_file, 'w') as f:
            json.dump(input_data, f)

        print(f"✅ Input saved to {input_file}")

    except Exception as e:
        print(f"❌ Error saving input: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to save input: {str(e)}")

    # Update run state
    run.status = "running"
    run.needs_input = False
    run.input_prompt = None
    run.execution_log.append(f"✅ User provided input: {response.input_value}")
    run.execution_log.append(f"🔄 Resuming workflow execution...")

    # Resume workflow execution
    background_tasks.add_task(execute_prd_workflow, run_id, run.request)

    return {
        "status": "resumed",
        "message": "Workflow resumed with user input",
        "run_id": run_id
    }


@app.get("/api/prd/runs", response_model=dict)
async def list_workflow_runs():
    """List all workflow runs"""
    runs = []
    for run_id, run in workflow_runs.items():
        runs.append({
            "run_id": run_id,
            "status": run.status,
            "progress": run.progress,
            "started_at": run.started_at.isoformat(),
            "completed_at": run.completed_at.isoformat() if run.completed_at else None,
            "feature_name": run.feature_name,
            "tickets_created": len(run.tickets)
        })

    return {
        "runs": runs,
        "total": len(runs)
    }


@app.delete("/api/prd/runs/{run_id}", response_model=dict)
async def delete_workflow_run(run_id: str):
    """Delete a workflow run from history"""
    if run_id not in workflow_runs:
        raise HTTPException(status_code=404, detail="Workflow run not found")

    # Clean up files
    try:
        input_file = Path(f"tmp/prd_workflow_input_{run_id}.json")
        if input_file.exists():
            input_file.unlink()

        workflow_input_file = Path(f"tmp/workflow_input_{run_id}.json")
        if workflow_input_file.exists():
            workflow_input_file.unlink()
    except Exception as e:
        print(f"⚠️  Error cleaning up files: {e}")

    del workflow_runs[run_id]

    return {
        "status": "deleted",
        "run_id": run_id,
        "message": "Workflow run deleted successfully"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "PRD Automation Workflow API",
        "timestamp": datetime.now().isoformat(),
        "active_runs": len([r for r in workflow_runs.values() if r.status == "running"]),
        "total_runs": len(workflow_runs)
    }


# ============================================================================
# STARTUP / SHUTDOWN
# ============================================================================

@app.on_event("startup")
async def startup_event():
    """Initialize on startup"""
    print("\n" + "="*70)
    print("🚀 PRD AUTOMATION WORKFLOW API")
    print("="*70)
    print("\n📋 Features:")
    print("   • Generate comprehensive 900-word PRDs")
    print("   • Create exactly 12 Linear tickets with Why explanations")
    print("   • Automatic Notion integration")
    print("   • Slack notifications")
    print("   • Human-in-the-loop support")
    print("\n" + "="*70)
    print("🌐 Server starting...")
    print("="*70 + "\n")

    # Create tmp directory if not exists
    Path("tmp").mkdir(exist_ok=True)


@app.on_event("shutdown")
async def shutdown_event():
    """Cleanup on shutdown"""
    print("\n" + "="*70)
    print("🛑 PRD AUTOMATION WORKFLOW API SHUTTING DOWN")
    print("="*70 + "\n")


# ============================================================================
# RUN SERVER
# ============================================================================

if __name__ == "__main__":
    import uvicorn

    # Set UTF-8 encoding
    if sys.platform == "win32":
        import io
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
        sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

    print("\n" + "="*70)
    print("🚀 STARTING PRD AUTOMATION WORKFLOW API")
    print("="*70)
    print("\n🌐 Server: http://localhost:8002")
    print("📚 API Docs: http://localhost:8002/docs")
    print("📊 Health Check: http://localhost:8002/health")
    print("\n💡 Example Usage:")
    print("""
    1. Start workflow:
       POST http://localhost:8002/api/prd/generate
       { "feature_request": "Your feature description..." }

    2. Check status (poll every 2-5 seconds):
       GET http://localhost:8002/api/prd/status/{run_id}

    3. Get results when completed:
       GET http://localhost:8002/api/prd/result/{run_id}
    """)
    print("="*70 + "\n")

    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8002,
        log_level="info",
        access_log=True
    )
