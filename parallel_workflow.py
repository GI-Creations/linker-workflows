import os
from dotenv import load_dotenv
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.tools.notion import NotionTools
from agno.workflow import Workflow, Step, Parallel
from agno.os import AgentOS

# Load environment variables from .env file
load_dotenv()

# Configure OpenRouter for Kimi K2
openrouter_key = os.getenv("OPENROUTER_API_KEY")
if openrouter_key:
    os.environ["OPENAI_API_KEY"] = openrouter_key
    os.environ["OPENAI_BASE_URL"] = "https://openrouter.ai/api/v1"
else:
    raise ValueError("OPENROUTER_API_KEY not found in environment variables")

# Notion Agent
notion_agent = Agent(
    name="Notion Manager",
    model=OpenAIChat(id="moonshotai/kimi-k2"),
    tools=[
        NotionTools(
            api_key=os.getenv("NOTION_API_KEY"),
            database_id=os.getenv("NOTION_DATABASE_ID"),
        )
    ],
    instructions=[
        "You manage Notion pages and databases.",
        "Create, update, and search for Notion pages based on requirements.",
    ],
    markdown=True,
)

# Linear Agent
linear_agent = Agent(
    name="Linear Task Manager",
    model=OpenAIChat(id="moonshotai/kimi-k2"),
    instructions=[
        "You manage Linear issues and projects.",
        "Create and update issues based on requirements.",
    ],
    markdown=True,
)

# Define individual steps
notion_step = Step(
    name="Update Notion",
    agent=notion_agent,
    description="Create or update Notion page with task details"
)

linear_step = Step(
    name="Create Linear Issue",
    agent=linear_agent,
    description="Create a Linear issue from the task data"
)

# Create parallel execution
parallel_updates = Parallel(
    notion_step,
    linear_step,
    name="ParallelUpdates",
    description="Update Notion and Linear simultaneously"
)

# Create workflow with parallel execution
parallel_workflow = Workflow(
    name="parallel-task-workflow",
    description="Update multiple platforms simultaneously",
    steps=[parallel_updates]
)

# Create AgentOS
agent_os = AgentOS(
    description="Parallel task management system",
    workflows=[parallel_workflow],
)

# Get the FastAPI app
app = agent_os.get_app()

if __name__ == "__main__":
    # Example: Run the parallel workflow
    parallel_workflow.print_response(
        "Create a high-priority task for fixing the login bug",
        markdown=True
    )
