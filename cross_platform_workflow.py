import os
from dotenv import load_dotenv
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.tools.notion import NotionTools
from agno.workflow import Workflow, Step, StepInput, StepOutput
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

# Linear Agent (for task management)
linear_agent = Agent(
    name="Linear Task Manager",
    model=OpenAIChat(id="moonshotai/kimi-k2"),
    # tools=[LinearTools()],  # Uncomment when Linear integration is available
    instructions=[
        "You manage Linear issues and projects.",
        "Create and update issues based on requirements.",
    ],
    markdown=True,
)

# Slack Notifier Function
def notify_slack(step_input: StepInput) -> StepOutput:
    """Send notification to Slack"""
    try:
        from slack_sdk import WebClient
        
        slack_client = WebClient(token=os.getenv("SLACK_BOT_TOKEN"))
        message = step_input.previous_step_content
        
        response = slack_client.chat_postMessage(
            channel=os.getenv("SLACK_CHANNEL", "#general"),
            text=f"🎉 Workflow completed: {message}"
        )
        
        return StepOutput(content="Slack notification sent successfully")
    except Exception as e:
        return StepOutput(content=f"Failed to send Slack notification: {str(e)}")

# Define workflow steps
notion_step = Step(
    name="Update Notion",
    agent=notion_agent,
    description="Create or update Notion page with task details"
)

linear_step = Step(
    name="Create Linear Issue",
    agent=linear_agent,
    description="Create a Linear issue from the Notion data"
)

slack_notification_step = Step(
    name="Notify Slack",
    executor=notify_slack,
    description="Send completion notification to Slack"
)

# Create the workflow
cross_platform_workflow = Workflow(
    name="notion-linear-slack-workflow",
    description="Sync data across Notion, Linear, and Slack",
    steps=[
        notion_step,
        linear_step,
        slack_notification_step
    ]
)

# Create AgentOS with the workflow
agent_os = AgentOS(
    description="Cross-platform task management system",
    workflows=[cross_platform_workflow],
)

# Get the FastAPI app
app = agent_os.get_app()

if __name__ == "__main__":
    # Example: Run the workflow directly
    cross_platform_workflow.print_response(
        "Create a task for implementing user authentication feature",
        markdown=True
    )
