"""
Custom Figma Tools for Agno Agent
Provides tools to interact with Figma API for design file management
"""

from agno.agent import Agent
from agno.tools import tool
from agno.models.openai import OpenAIChat
import requests
from typing import Dict, List, Any, Optional
import os
from dotenv import load_dotenv

load_dotenv()

# Get Figma token from environment
FIGMA_TOKEN = os.getenv("FIGMA_TOKEN")


@tool
def get_figma_file(file_key: str, figma_token: str = FIGMA_TOKEN) -> dict:
    """Get information about a Figma file.
    
    Args:
        file_key: The Figma file key from the URL
        figma_token: Your Figma personal access token
    
    Returns:
        Information about the Figma file including document structure
    """
    if not figma_token:
        return {"error": "Figma token not provided"}
    
    headers = {"X-Figma-Token": figma_token}
    url = f"https://api.figma.com/v1/files/{file_key}"
    
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        return {"error": str(e)}


@tool
def get_figma_file_nodes(file_key: str, node_ids: List[str], figma_token: str = FIGMA_TOKEN) -> dict:
    """Get specific nodes from a Figma file.
    
    Args:
        file_key: The Figma file key from the URL
        node_ids: List of node IDs to retrieve
        figma_token: Your Figma personal access token
    
    Returns:
        Information about the specified nodes
    """
    if not figma_token:
        return {"error": "Figma token not provided"}
    
    headers = {"X-Figma-Token": figma_token}
    ids_param = ",".join(node_ids)
    url = f"https://api.figma.com/v1/files/{file_key}/nodes?ids={ids_param}"
    
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        return {"error": str(e)}


@tool
def get_figma_images(
    file_key: str, 
    node_ids: List[str], 
    scale: float = 1.0,
    format: str = "png",
    figma_token: str = FIGMA_TOKEN
) -> dict:
    """Export images from Figma file nodes.
    
    Args:
        file_key: The Figma file key from the URL
        node_ids: List of node IDs to export as images
        scale: Scale factor for the images (1.0 = 1x, 2.0 = 2x, etc.)
        format: Image format (png, jpg, svg, pdf)
        figma_token: Your Figma personal access token
    
    Returns:
        URLs to download the exported images
    """
    if not figma_token:
        return {"error": "Figma token not provided"}
    
    headers = {"X-Figma-Token": figma_token}
    ids_param = ",".join(node_ids)
    url = f"https://api.figma.com/v1/images/{file_key}"
    params = {
        "ids": ids_param,
        "scale": scale,
        "format": format
    }
    
    try:
        response = requests.get(url, headers=headers, params=params)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        return {"error": str(e)}


@tool
def get_figma_comments(file_key: str, figma_token: str = FIGMA_TOKEN) -> dict:
    """Get all comments from a Figma file.
    
    Args:
        file_key: The Figma file key from the URL
        figma_token: Your Figma personal access token
    
    Returns:
        List of comments in the file
    """
    if not figma_token:
        return {"error": "Figma token not provided"}
    
    headers = {"X-Figma-Token": figma_token}
    url = f"https://api.figma.com/v1/files/{file_key}/comments"
    
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        return {"error": str(e)}


@tool
def post_figma_comment(
    file_key: str, 
    message: str,
    client_meta: Dict[str, float],
    figma_token: str = FIGMA_TOKEN
) -> dict:
    """Post a comment to a Figma file.
    
    Args:
        file_key: The Figma file key from the URL
        message: The comment message
        client_meta: Position metadata (x, y coordinates and node_id)
        figma_token: Your Figma personal access token
    
    Returns:
        The created comment
    """
    if not figma_token:
        return {"error": "Figma token not provided"}
    
    headers = {
        "X-Figma-Token": figma_token,
        "Content-Type": "application/json"
    }
    url = f"https://api.figma.com/v1/files/{file_key}/comments"
    data = {
        "message": message,
        "client_meta": client_meta
    }
    
    try:
        response = requests.post(url, headers=headers, json=data)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        return {"error": str(e)}


@tool
def get_figma_team_projects(team_id: str, figma_token: str = FIGMA_TOKEN) -> dict:
    """Get all projects in a Figma team.
    
    Args:
        team_id: The Figma team ID
        figma_token: Your Figma personal access token
    
    Returns:
        List of projects in the team
    """
    if not figma_token:
        return {"error": "Figma token not provided"}
    
    headers = {"X-Figma-Token": figma_token}
    url = f"https://api.figma.com/v1/teams/{team_id}/projects"
    
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        return {"error": str(e)}


@tool
def get_figma_project_files(project_id: str, figma_token: str = FIGMA_TOKEN) -> dict:
    """Get all files in a Figma project.
    
    Args:
        project_id: The Figma project ID
        figma_token: Your Figma personal access token
    
    Returns:
        List of files in the project
    """
    if not figma_token:
        return {"error": "Figma token not provided"}
    
    headers = {"X-Figma-Token": figma_token}
    url = f"https://api.figma.com/v1/projects/{project_id}/files"
    
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        return {"error": str(e)}


# Create an agent with Figma tools
def create_figma_agent(figma_token: Optional[str] = None) -> Agent:
    """Create an Agno agent with Figma tools.
    
    Args:
        figma_token: Optional Figma personal access token
    
    Returns:
        Agent configured with Figma tools
    """
    if figma_token:
        global FIGMA_TOKEN
        FIGMA_TOKEN = figma_token
    
    agent = Agent(
        name="Figma Assistant",
        model=OpenAIChat(id="gpt-4"),
        tools=[
            get_figma_file,
            get_figma_file_nodes,
            get_figma_images,
            get_figma_comments,
            post_figma_comment,
            get_figma_team_projects,
            get_figma_project_files,
        ],
        instructions=[
            "You are a Figma assistant that helps users interact with Figma files.",
            "You can retrieve file information, export images, manage comments, and browse projects.",
            "Always provide clear and helpful responses about Figma designs.",
        ],
        markdown=True,
    )
    
    return agent


# Example usage
if __name__ == "__main__":
    from rich.console import Console
    
    console = Console()
    
    # Check if token is available
    if not FIGMA_TOKEN:
        console.print("[red]⚠️  FIGMA_TOKEN not found in environment variables[/red]")
        console.print("\nTo use this tool:")
        console.print("1. Get your Figma personal access token from: https://www.figma.com/developers/api#access-tokens")
        console.print("2. Add it to your .env file: FIGMA_TOKEN=your_token_here")
    else:
        console.print("[green]✅ Figma token found![/green]")
        
        # Create the agent
        figma_agent = create_figma_agent()
        
        console.print("\n[cyan]Figma Agent created with the following tools:[/cyan]")
        for tool in figma_agent.tools:
            console.print(f"  • {tool.name}")
        
        # Example: Get file information
        console.print("\n[yellow]Example usage:[/yellow]")
        console.print("figma_agent.print_response('Get information about Figma file with key: ABC123')")
