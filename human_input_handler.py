#!/usr/bin/env python3
"""
Human Input Handler for Workflow System
Replaces input() calls with API-based human-in-the-loop functionality
"""

import os
import sys
import json
import time
from typing import Optional, Dict, Any

class HumanInputHandler:
    """
    Handles human input requests in workflows by pausing execution
    and waiting for input from the frontend API
    """
    
    def __init__(self, run_id: str = None):
        self.run_id = run_id or os.getenv('WORKFLOW_RUN_ID')
        self.input_file = f"tmp/workflow_input_{self.run_id}.json" if self.run_id else None
        self.is_auto_mode = os.getenv('WORKFLOW_AUTO_MODE') == '1'
        
    def request_input(self, prompt: str, input_type: str = "text", default: str = None, options: list = None) -> str:
        """
        Request input from user through the API system
        
        Args:
            prompt: The question/prompt to show the user
            input_type: Type of input ("text", "choice", "file_path", "notion_page", "slack_channel")
            default: Default value if user doesn't provide input
            options: List of options for choice type
            
        Returns:
            User's input as string
        """
        
        # In auto mode, return defaults for common inputs
        if self.is_auto_mode:
            return self._get_auto_mode_default(prompt, input_type, default)
        
        # If no run_id, fall back to regular input (for standalone execution)
        if not self.run_id:
            print(f"\n💬 {prompt}")
            if options:
                for i, option in enumerate(options, 1):
                    print(f"   {i}. {option}")
            
            try:
                user_input = input("   Your input: ").strip()
                return user_input if user_input else (default or "")
            except (EOFError, KeyboardInterrupt):
                return default or ""
        
        # API-based input request
        return self._request_api_input(prompt, input_type, default, options)
    
    def _get_auto_mode_default(self, prompt: str, input_type: str, default: str) -> str:
        """Get default values for auto mode"""
        
        # Common auto-mode defaults
        auto_defaults = {
            "notion_page": "2a2f4fd993ce801aa971cb00c5eef6a8",  # Default Notion page
            "slack_channel": "#general",
            "file_path": "demo_input.txt",
            "company_name": "Financial Company",
            "knowledge_base": "My Research Papers",
            "research_area": "general",
            "voice_id": "default"
        }
        
        # Check prompt for specific patterns
        prompt_lower = prompt.lower()
        
        if "notion" in prompt_lower and ("page" in prompt_lower or "id" in prompt_lower):
            return auto_defaults["notion_page"]
        elif "slack" in prompt_lower and "channel" in prompt_lower:
            return auto_defaults["slack_channel"]
        elif "file" in prompt_lower and "path" in prompt_lower:
            return auto_defaults["file_path"]
        elif "company" in prompt_lower and "name" in prompt_lower:
            return auto_defaults["company_name"]
        elif "knowledge" in prompt_lower and "base" in prompt_lower:
            return auto_defaults["knowledge_base"]
        elif "voice" in prompt_lower and "id" in prompt_lower:
            return auto_defaults["voice_id"]
        elif "research" in prompt_lower and "area" in prompt_lower:
            return auto_defaults["research_area"]
        elif default:
            return default
        else:
            return "auto"
    
    def _request_api_input(self, prompt: str, input_type: str, default: str, options: list) -> str:
        """Request input through the API system"""
        
        # Create input request
        input_request = {
            "prompt": prompt,
            "type": input_type,
            "default": default,
            "options": options or [],
            "timestamp": time.time()
        }
        
        # Save request to file (backend will detect this)
        if self.input_file:
            os.makedirs(os.path.dirname(self.input_file), exist_ok=True)
            with open(self.input_file, 'w') as f:
                json.dump(input_request, f)
        
        # Signal that we need input (this will be detected by the backend)
        print(f"🔔 HUMAN_INPUT_REQUIRED: {prompt}")
        
        # Wait for input file to be updated with response
        max_wait = 300  # 5 minutes timeout
        start_time = time.time()
        
        while time.time() - start_time < max_wait:
            if self.input_file and os.path.exists(self.input_file):
                try:
                    with open(self.input_file, 'r') as f:
                        data = json.load(f)
                    
                    # Check if response is available
                    if 'response' in data:
                        response = data['response']
                        
                        # Clean up the file
                        try:
                            os.remove(self.input_file)
                        except:
                            pass
                        
                        print(f"✅ Received input: {response}")
                        return response
                        
                except (json.JSONDecodeError, FileNotFoundError):
                    pass
            
            time.sleep(1)  # Check every second
        
        # Timeout - return default
        print(f"⏰ Input timeout - using default: {default or 'none'}")
        return default or ""

# Global instance
_input_handler = None

def get_input_handler() -> HumanInputHandler:
    """Get or create the global input handler"""
    global _input_handler
    if _input_handler is None:
        _input_handler = HumanInputHandler()
    return _input_handler

def human_input(prompt: str, input_type: str = "text", default: str = None, options: list = None) -> str:
    """
    Human-in-the-loop input function to replace input()
    
    Usage examples:
        # Basic text input
        name = human_input("Enter your name:")
        
        # Notion page ID
        page_id = human_input("Enter Notion page ID:", "notion_page", "default_page_id")
        
        # Slack channel
        channel = human_input("Enter Slack channel:", "slack_channel", "#general")
        
        # Multiple choice
        choice = human_input("Select option:", "choice", "1", ["Option 1", "Option 2", "Option 3"])
        
        # File path
        file_path = human_input("Enter file path:", "file_path", "default.txt")
    """
    handler = get_input_handler()
    return handler.request_input(prompt, input_type, default, options)

def notion_page_input(prompt: str = "Enter Notion page ID:", default: str = None) -> str:
    """Specialized function for Notion page ID input"""
    return human_input(prompt, "notion_page", default or "2a2f4fd993ce801aa971cb00c5eef6a8")

def slack_channel_input(prompt: str = "Enter Slack channel:", default: str = "#general") -> str:
    """Specialized function for Slack channel input"""
    channel = human_input(prompt, "slack_channel", default)
    if channel and not channel.startswith("#"):
        channel = f"#{channel}"
    return channel

def file_path_input(prompt: str = "Enter file path:", default: str = None) -> str:
    """Specialized function for file path input"""
    return human_input(prompt, "file_path", default)

def choice_input(prompt: str, options: list, default: str = None) -> str:
    """Specialized function for multiple choice input"""
    return human_input(prompt, "choice", default, options)

# Monkey patch input() function in auto mode
if os.getenv('WORKFLOW_AUTO_MODE') == '1':
    import builtins
    
    def auto_input(prompt=""):
        """Replacement for input() in auto mode"""
        handler = get_input_handler()
        return handler.request_input(prompt, "text", "")
    
    # Replace built-in input function
    builtins.input = auto_input

if __name__ == "__main__":
    # Test the input handler
    print("🧪 Testing Human Input Handler")
    print("="*50)
    
    # Test different input types
    name = human_input("What's your name?", "text", "Test User")
    print(f"Name: {name}")
    
    notion_page = notion_page_input("Enter Notion page ID:")
    print(f"Notion page: {notion_page}")
    
    slack_channel = slack_channel_input("Enter Slack channel:")
    print(f"Slack channel: {slack_channel}")
    
    choice = choice_input("Select an option:", ["Option A", "Option B", "Option C"], "1")
    print(f"Choice: {choice}")
    
    print("\n✅ Test completed!")
