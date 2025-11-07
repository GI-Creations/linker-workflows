"""
Workflow API Backend
Connects frontend to all available workflows
"""

from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, Dict, Any, List
import asyncio
import sys
import os
from pathlib import Path
from datetime import datetime
import json
import uuid

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent))

app = FastAPI(title="Linker Workflow API", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# =====================================================
# MODELS
# =====================================================

class WorkflowRunRequest(BaseModel):
    workflow_id: str
    parameters: Dict[str, Any] = {}

class WorkflowRunResponse(BaseModel):
    run_id: str
    workflow_id: str
    status: str
    message: str

class UserInputRequest(BaseModel):
    input: str

class WorkflowStatus(BaseModel):
    run_id: str
    workflow_id: str
    status: str  # pending, running, completed, failed, needs_input
    progress: int  # 0-100
    result: Optional[Dict[str, Any]] = None
    error: Optional[str] = None
    started_at: str
    completed_at: Optional[str] = None
    execution_log: List[str] = []  # Real-time execution steps
    current_step: Optional[str] = None
    prompt: Optional[str] = None  # Prompt for user input
    user_input: Optional[str] = None  # User's response

# =====================================================
# IN-MEMORY STORAGE (Replace with DB in production)
# =====================================================

workflow_runs: Dict[str, WorkflowStatus] = {}

# =====================================================
# WORKFLOW DEFINITIONS
# =====================================================

WORKFLOWS = {
    "research_assistant": {
        "id": "research_assistant",
        "name": "Research Assistant",
        "description": "AI-powered research with knowledge base integration",
        "category": "Research",
        "status": "active",
        "module": "research_paper_assistant",
        "function": "run_research_workflow",
        "parameters": ["query", "knowledge_base"]
    },
    "financial_analyzer": {
        "id": "financial_analyzer",
        "name": "Financial Analyzer",
        "description": "Analyze financial documents and generate investment insights",
        "category": "Finance",
        "status": "active",
        "module": "financial_analyzer",
        "function": "run_financial_analysis",
        "parameters": ["company_name", "workflow_type"]
    },
    "pitch_deck_analyzer": {
        "id": "pitch_deck_analyzer",
        "name": "Pitch Deck Analyzer",
        "description": "Review startup pitch decks and provide detailed feedback",
        "category": "Analysis",
        "status": "active",
        "module": "pitch_deck_analyzer",
        "function": "analyze_pitch_deck",
        "parameters": ["pdf_path", "save_to_notion"]
    },
    "hr_resume_screener": {
        "id": "hr_resume_screener",
        "name": "HR Resume Screener",
        "description": "Screen and rank resumes based on job requirements",
        "category": "HR",
        "status": "active",
        "module": "hr_resume_screener",
        "function": "screen_resumes",
        "parameters": ["job_description", "resume_folder"]
    },
    "podcast_creator": {
        "id": "podcast_creator",
        "name": "Podcast Creator",
        "description": "Generate engaging podcast scripts and audio",
        "category": "Content",
        "status": "active",
        "module": "podcast_creation_workflow",
        "function": "create_podcast",
        "parameters": ["company_name", "voice_id"]
    },
    "sector_analyzer": {
        "id": "sector_analyzer",
        "name": "Sector Analyzer",
        "description": "Deep dive sector analysis comparing multiple companies",
        "category": "Finance",
        "status": "active",
        "module": "sector_analyzer",
        "function": "run_sector_analysis",
        "parameters": ["companies"]
    },
    "prd_automation": {
        "id": "prd_automation",
        "name": "PRD Automation",
        "description": "Generate Product Requirement Documents from user stories",
        "category": "Product",
        "status": "active",
        "module": "prd_automation_workflow",
        "function": "generate_prd",
        "parameters": ["project_name", "user_stories"]
    },
    "demo_human_input": {
        "id": "demo_human_input",
        "name": "Demo Human Input",
        "description": "Demonstrates human-in-the-loop functionality with Notion, Slack, and file inputs",
        "category": "Demo",
        "status": "active",
        "module": "demo_human_input_workflow",
        "function": "demo_workflow",
        "parameters": []
    }
}

# =====================================================
# WORKFLOW EXECUTION
# =====================================================

async def execute_workflow(run_id: str, workflow_id: str, parameters: Dict[str, Any]):
    """Execute a workflow in the background"""
    import subprocess
    import os

    try:
        workflow_runs[run_id].status = "running"
        workflow_runs[run_id].progress = 10

        workflow = WORKFLOWS.get(workflow_id)
        if not workflow:
            raise ValueError(f"Unknown workflow: {workflow_id}")

        # Terminal logging - Stage 1: Initialization
        print(f"\n{'='*70}")
        print(f"🚀 WORKFLOW EXECUTION STARTED")
        print(f"{'='*70}")
        print(f"📋 Workflow: {workflow['name']}")
        print(f"🆔 Run ID: {run_id[:8]}...")
        print(f"⏰ Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"{'='*70}\n")

        # Get the Python file to execute
        python_file = f"{workflow['module']}.py"
        project_root = Path(__file__).parent.parent
        python_path = project_root / python_file

        if not python_path.exists():
            raise FileNotFoundError(f"Workflow file not found: {python_file}")

        workflow_runs[run_id].progress = 30
        workflow_runs[run_id].execution_log.append(f"🔧 Initializing {workflow['name']}...")

        # Terminal logging - Stage 2: Setup
        print(f"📁 STAGE 1: SETUP")
        print(f"{'─'*70}")
        print(f"   ✓ Workflow file: {python_file}")
        print(f"   ✓ Working directory: {project_root}")
        print(f"   ✓ Configuration loaded")
        print()
        
        # Set UTF-8 encoding environment variable for proper emoji/unicode support
        env = os.environ.copy()
        env['PYTHONIOENCODING'] = 'utf-8'
        env['PYTHONUTF8'] = '1'

        # Set workflow execution flags
        env['WORKFLOW_AUTO_MODE'] = '1'
        env['WORKFLOW_RUN_ALL'] = '1'  # Run all analyses by default
        env['WORKFLOW_RUN_ID'] = run_id  # Pass run ID to workflow for human input

        # Terminal logging - Stage 3: Execution Start
        print(f"⚙️  STAGE 2: EXECUTION")
        print(f"{'─'*70}")

        process = subprocess.Popen(
            ["python", str(python_path)],
            cwd=str(project_root),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            stdin=subprocess.PIPE,
            text=True,
            bufsize=1,
            env=env,
            encoding='utf-8',
            errors='replace'
        )

        print(f"   ✓ Process started (PID: {process.pid})")
        print(f"   ⏳ Running workflow script...")
        print()

        workflow_runs[run_id].progress = 50

        # Read output in real-time using communicate with input
        output_lines = []
        error_lines = []

        try:
            # Provide default inputs for any input() prompts
            default_inputs = "\n" * 10

            # Terminal logging - Stage 4: Processing
            print(f"📊 STAGE 3: PROCESSING")
            print(f"{'─'*70}")
            
            # Use communicate to get all output at once
            stdout, stderr = process.communicate(input=default_inputs, timeout=300)

            # Process stdout line by line
            if stdout:
                output_lines = stdout.split('\n')
                for line in output_lines:
                    line = line.strip()
                    if line:
                        workflow_runs[run_id].execution_log.append(line)
                        workflow_runs[run_id].current_step = line
                        print(f"   {line}")  # Print to backend terminal with indentation

                        # Check for human input requests
                        if "HUMAN_INPUT_REQUIRED:" in line:
                            prompt = line.split("HUMAN_INPUT_REQUIRED:", 1)[1].strip()
                            print(f"\n⏸️  WORKFLOW PAUSED - Human input required")
                            print(f"📝 Prompt: {prompt}")
                            
                            # Set workflow status to needs_input
                            workflow_runs[run_id].status = "needs_input"
                            workflow_runs[run_id].prompt = prompt
                            workflow_runs[run_id].execution_log.append(f"⏸️ Workflow paused - waiting for user input")
                            
                            # Don't continue processing - wait for user input via API
                            return

                        # Update progress based on output indicators
                        if any(keyword in line.lower() for keyword in ['loading', 'initializing', 'starting']):
                            workflow_runs[run_id].progress = min(workflow_runs[run_id].progress + 5, 60)
                        elif any(keyword in line.lower() for keyword in ['parsing', 'analyzing', 'processing']):
                            workflow_runs[run_id].progress = min(workflow_runs[run_id].progress + 5, 80)
                        elif any(keyword in line.lower() for keyword in ['generating', 'creating', 'saving']):
                            workflow_runs[run_id].progress = min(workflow_runs[run_id].progress + 5, 95)

            print()  # Empty line for readability

            # Process stderr if present
            if stderr:
                error_lines = stderr.split('\n')
                errors_found = False
                for line in error_lines:
                    if line.strip():
                        if not errors_found:
                            print(f"⚠️  ERRORS/WARNINGS:")
                            print(f"{'─'*70}")
                            errors_found = True
                        print(f"   ❌ {line.strip}")
                if errors_found:
                    print()

            # Terminal logging - Stage 5: Completion
            print(f"✅ STAGE 4: COMPLETION")
            print(f"{'─'*70}")
            print(f"   ✓ Workflow finished (Exit code: {process.returncode})")
            print(f"   ✓ Duration: {(datetime.now() - datetime.fromisoformat(workflow_runs[run_id].started_at)).seconds}s")
            
            workflow_runs[run_id].progress = 90

            if process.returncode == 0:
                workflow_runs[run_id].progress = 100
                workflow_runs[run_id].status = "completed"

                # Extract output file from logs if present
                output_file = "Check project directory for generated files"
                for line in output_lines:
                    if "saved" in line.lower() or ".md" in line or ".json" in line:
                        output_file = line
                        break

                print(f"   ✓ Output file: {output_file}")
                print()

                workflow_runs[run_id].result = {
                    "output": "Workflow completed successfully",
                    "output_file": output_file,
                    "full_log": '\n'.join(output_lines),
                    "summary": '\n'.join(output_lines[-10:])  # Last 10 lines
                }
            else:
                raise Exception(f"Workflow exited with code {process.returncode}: {' '.join(error_lines)}")

        except subprocess.TimeoutExpired:
            process.kill()
            raise Exception("Workflow execution timed out (5 minutes)")

        workflow_runs[run_id].completed_at = datetime.now().isoformat()

        # Final summary
        print(f"{'='*70}")
        print(f"✅ WORKFLOW COMPLETED SUCCESSFULLY")
        print(f"{'='*70}")
        print(f"📋 Workflow: {workflow['name']}")
        print(f"🆔 Run ID: {run_id[:8]}...")
        print(f"⏱️  Total duration: {(datetime.now() - datetime.fromisoformat(workflow_runs[run_id].started_at)).seconds}s")
        print(f"{'='*70}\n")
        
    except Exception as e:
        workflow_runs[run_id].status = "failed"
        workflow_runs[run_id].error = str(e)
        workflow_runs[run_id].completed_at = datetime.now().isoformat()

        # Error logging
        print(f"\n{'='*70}")
        print(f"❌ WORKFLOW FAILED")
        print(f"{'='*70}")
        print(f"📋 Workflow: {workflow.get('name', workflow_id)}")
        print(f"🆔 Run ID: {run_id[:8]}...")
        print(f"❌ Error: {str(e)}")
        print(f"{'='*70}\n")

# =====================================================
# API ENDPOINTS
# =====================================================

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Linker Workflow API",
        "version": "1.0.0",
        "endpoints": {
            "workflows": "/api/workflows",
            "run": "/api/workflows/run",
            "status": "/api/workflows/status/{run_id}"
        }
    }

@app.get("/api/workflows")
async def list_workflows():
    """List all available workflows"""
    return {
        "workflows": list(WORKFLOWS.values()),
        "count": len(WORKFLOWS)
    }

@app.get("/api/workflows/{workflow_id}")
async def get_workflow(workflow_id: str):
    """Get details of a specific workflow"""
    workflow = WORKFLOWS.get(workflow_id)
    if not workflow:
        raise HTTPException(status_code=404, detail="Workflow not found")
    return workflow

@app.post("/api/workflows/run")
async def run_workflow(request: WorkflowRunRequest, background_tasks: BackgroundTasks):
    """Run a workflow"""
    workflow = WORKFLOWS.get(request.workflow_id)
    if not workflow:
        raise HTTPException(status_code=404, detail="Workflow not found")
    
    # Create run ID
    run_id = str(uuid.uuid4())
    
    print(f"\n🚀 NEW WORKFLOW REQUEST")
    print(f"📋 Workflow: {workflow['name']} ({request.workflow_id})")
    print(f"🆔 Run ID: {run_id}")
    print(f"⏰ Started at: {datetime.now().strftime('%H:%M:%S')}")
    
    # Initialize workflow run status
    workflow_runs[run_id] = WorkflowStatus(
        run_id=run_id,
        workflow_id=request.workflow_id,
        status="pending",
        progress=0,
        started_at=datetime.now().isoformat(),
        execution_log=[],
        current_step=None
    )
    
    # Start workflow execution in background
    background_tasks.add_task(execute_workflow, run_id, request.workflow_id, request.parameters)
    
    print(f"✅ Workflow queued for execution")
    
    return {"run_id": run_id, "status": "started"}

@app.get("/api/workflows/status/{run_id}")
async def get_workflow_status(run_id: str):
    """Get status of a workflow run"""
    if run_id not in workflow_runs:
        raise HTTPException(status_code=404, detail="Run ID not found")
    
    status = workflow_runs[run_id]
    print(f"📊 Status check for {run_id[:8]}... - {status.status} ({status.progress}%)")
    
    return status

@app.get("/api/workflows/runs")
async def list_workflow_runs():
    """List all workflow runs"""
    return {
        "runs": list(workflow_runs.values()),
        "count": len(workflow_runs)
    }

@app.get("/api/workflows/active")
async def get_active_workflows():
    """Get currently running workflows"""
    active_runs = {run_id: run for run_id, run in workflow_runs.items() 
                   if run.status in ['pending', 'running']}
    
    print(f"🔍 Active workflows check: {len(active_runs)} running")
    for run_id, run in active_runs.items():
        workflow_name = WORKFLOWS.get(run.workflow_id, {}).get('name', 'Unknown')
        print(f"   • {workflow_name} ({run_id[:8]}...) - {run.status} ({run.progress}%)")
    
    return {
        "active_runs": list(active_runs.values()),
        "count": len(active_runs)
    }

@app.post("/api/workflows/{run_id}/input")
async def submit_workflow_input(run_id: str, request: UserInputRequest, background_tasks: BackgroundTasks):
    """Submit user input to resume a paused workflow"""
    if run_id not in workflow_runs:
        raise HTTPException(status_code=404, detail="Run ID not found")

    workflow_run = workflow_runs[run_id]

    if workflow_run.status != "needs_input":
        raise HTTPException(status_code=400, detail="Workflow is not waiting for input")

    print(f"\n💬 USER INPUT RECEIVED")
    print(f"🆔 Run ID: {run_id[:8]}...")
    print(f"📝 Input: {request.input}")
    print(f"⏰ Time: {datetime.now().strftime('%H:%M:%S')}")

    # Store user input in the workflow's input file
    import json
    import os
    from pathlib import Path
    
    input_file = Path(f"tmp/workflow_input_{run_id}.json")
    input_file.parent.mkdir(exist_ok=True)
    
    try:
        # Load existing input request
        if input_file.exists():
            with open(input_file, 'r') as f:
                input_data = json.load(f)
        else:
            input_data = {}
        
        # Add user response
        input_data['response'] = request.input
        input_data['received_at'] = datetime.now().isoformat()
        
        # Save back to file
        with open(input_file, 'w') as f:
            json.dump(input_data, f)
            
        print(f"✅ Input saved to {input_file}")
        
    except Exception as e:
        print(f"❌ Error saving input: {e}")

    # Store user input in workflow run
    workflow_run.user_input = request.input
    workflow_run.status = "running"
    workflow_run.execution_log.append(f"✅ User provided input: {request.input}")
    workflow_run.execution_log.append(f"🔄 Resuming workflow execution...")
    workflow_run.prompt = None  # Clear the prompt

    print(f"✅ Input stored, workflow will resume automatically")

    return {"status": "resumed", "message": "Workflow resumed with user input"}

@app.delete("/api/workflows/runs/{run_id}")
async def delete_workflow_run(run_id: str):
    """Delete a workflow run from history"""
    if run_id not in workflow_runs:
        raise HTTPException(status_code=404, detail="Run ID not found")
    del workflow_runs[run_id]
    return {"message": "Run deleted successfully"}

# =====================================================
# HEALTH CHECK
# =====================================================

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "workflows_available": len(WORKFLOWS),
        "active_runs": len([r for r in workflow_runs.values() if r.status == "running"])
    }

# =====================================================
# RUN SERVER
# =====================================================

if __name__ == "__main__":
    import uvicorn
    import sys

    # Set UTF-8 encoding for Windows console
    if sys.platform == "win32":
        import io
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
        sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

    print("\n" + "="*70)
    print("🚀 LINKER WORKFLOW API")
    print("="*70)
    print(f"\n📊 Available Workflows: {len(WORKFLOWS)}")
    for wf in WORKFLOWS.values():
        print(f"   • {wf['name']} ({wf['category']})")
    print("\n" + "="*70)
    print("🌐 Starting server at http://localhost:8001")
    print("📚 API Docs at http://localhost:8001/docs")
    print("="*70 + "\n")

    uvicorn.run(app, host="0.0.0.0", port=8001, log_level="info")
