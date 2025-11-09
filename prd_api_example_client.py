#!/usr/bin/env python3
"""
Example client for PRD Automation Workflow API
Demonstrates how to use the FastAPI endpoints
"""

import requests
import time
import json
from typing import Dict, Any

# API Configuration
API_BASE_URL = "http://localhost:8002"


class PRDWorkflowClient:
    """Client for interacting with PRD Automation Workflow API"""

    def __init__(self, base_url: str = API_BASE_URL):
        self.base_url = base_url.rstrip('/')

    def generate_prd(self, feature_request: str, slack_channel: str = "#general",
                     notion_db_id: str = None, auto_mode: bool = True) -> Dict[str, Any]:
        """
        Start PRD generation workflow

        Returns:
            dict with run_id and polling information
        """
        url = f"{self.base_url}/api/prd/generate"

        payload = {
            "feature_request": feature_request,
            "slack_channel": slack_channel,
            "auto_mode": auto_mode
        }

        if notion_db_id:
            payload["notion_db_id"] = notion_db_id

        response = requests.post(url, json=payload)
        response.raise_for_status()

        return response.json()

    def generate_prd_structured(self, title: str, context: str,
                                business_goals: list, key_requirements: list,
                                constraints: list = None, target_users: list = None,
                                slack_channel: str = "#general") -> Dict[str, Any]:
        """
        Start PRD generation with structured input

        Returns:
            dict with run_id and polling information
        """
        url = f"{self.base_url}/api/prd/generate/structured"

        payload = {
            "title": title,
            "context": context,
            "business_goals": business_goals,
            "key_requirements": key_requirements,
            "constraints": constraints or [],
            "target_users": target_users or [],
            "slack_channel": slack_channel
        }

        response = requests.post(url, json=payload)
        response.raise_for_status()

        return response.json()

    def get_status(self, run_id: str) -> Dict[str, Any]:
        """Get workflow status and progress"""
        url = f"{self.base_url}/api/prd/status/{run_id}"
        response = requests.get(url)
        response.raise_for_status()
        return response.json()

    def get_result(self, run_id: str) -> Dict[str, Any]:
        """Get final workflow results (only when completed)"""
        url = f"{self.base_url}/api/prd/result/{run_id}"
        response = requests.get(url)
        response.raise_for_status()
        return response.json()

    def submit_input(self, run_id: str, input_value: str) -> Dict[str, Any]:
        """Submit user input to resume paused workflow"""
        url = f"{self.base_url}/api/prd/{run_id}/input"
        payload = {"input_value": input_value}
        response = requests.post(url, json=payload)
        response.raise_for_status()
        return response.json()

    def wait_for_completion(self, run_id: str, poll_interval: int = 3,
                           timeout: int = 600, verbose: bool = True) -> Dict[str, Any]:
        """
        Poll workflow status until completion or timeout

        Args:
            run_id: Workflow run ID
            poll_interval: Seconds between polls (default: 3)
            timeout: Maximum wait time in seconds (default: 600 = 10 min)
            verbose: Print progress updates

        Returns:
            Final workflow result
        """
        start_time = time.time()

        while True:
            elapsed = time.time() - start_time

            if elapsed > timeout:
                raise TimeoutError(f"Workflow did not complete within {timeout} seconds")

            # Get status
            status = self.get_status(run_id)

            if verbose:
                print(f"⏳ Status: {status['status']} | Progress: {status['progress_percent']}% | "
                      f"Step: {status.get('current_step', 'N/A')}")

            # Check if needs human input
            if status['status'] == 'needs_input':
                print(f"\n⏸️  Workflow paused - Human input required!")
                print(f"📝 Prompt: {status['input_prompt']}")
                print(f"💡 You need to call submit_input() with the user's response\n")
                return status

            # Check if completed
            if status['status'] == 'completed':
                if verbose:
                    print(f"\n✅ Workflow completed in {elapsed:.1f} seconds!")

                # Get final result
                result = self.get_result(run_id)
                return result

            # Check if failed
            if status['status'] == 'failed':
                error_msg = status.get('error', 'Unknown error')
                raise Exception(f"Workflow failed: {error_msg}")

            # Wait before next poll
            time.sleep(poll_interval)

    def health_check(self) -> Dict[str, Any]:
        """Check API health"""
        url = f"{self.base_url}/health"
        response = requests.get(url)
        response.raise_for_status()
        return response.json()


# ============================================================================
# EXAMPLE USAGE
# ============================================================================

def example_simple_workflow():
    """Example: Simple PRD generation with free-form text"""

    print("\n" + "="*70)
    print("📝 EXAMPLE 1: Simple PRD Generation")
    print("="*70 + "\n")

    client = PRDWorkflowClient()

    # Check API health
    health = client.health_check()
    print(f"✅ API Status: {health['status']}\n")

    # Feature request
    feature_request = """Real-time Collaboration Editor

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

    # Start workflow
    print("🚀 Starting PRD workflow...")
    response = client.generate_prd(
        feature_request=feature_request,
        slack_channel="#product-team",
        auto_mode=True
    )

    run_id = response['run_id']
    print(f"✅ Workflow started!")
    print(f"🆔 Run ID: {run_id}\n")

    # Wait for completion
    try:
        result = client.wait_for_completion(run_id, poll_interval=3, verbose=True)

        print("\n" + "="*70)
        print("📊 RESULTS")
        print("="*70 + "\n")

        # PRD
        if result.get('prd'):
            prd = result['prd']
            print(f"📄 PRD Generated:")
            print(f"   • Feature: {prd['feature_name']}")
            print(f"   • Word Count: {prd['word_count']} words")
            print(f"   • Sections: {len(prd['sections'])}")
            if prd.get('notion_page_url'):
                print(f"   • Notion: {prd['notion_page_url']}")
            print()

        # Tickets
        print(f"🎫 Linear Tickets: {result['tickets_created']}")
        for i, ticket in enumerate(result.get('tickets', [])[:3], 1):  # Show first 3
            print(f"\n   {i}. {ticket['priority_icon']} {ticket['title']}")
            print(f"      • ID: {ticket['ticket_id']}")
            print(f"      • Priority: {ticket['priority']} | Points: {ticket['story_points']}")
            print(f"      • Why: {ticket['why'][:100]}...")

        if len(result.get('tickets', [])) > 3:
            print(f"\n   ... and {len(result['tickets']) - 3} more tickets")

        # Statistics
        print(f"\n📊 By Priority:")
        for priority, count in result.get('tickets_by_priority', {}).items():
            print(f"   • {priority}: {count} tickets")

        print(f"\n📂 By Category:")
        for category, count in result.get('tickets_by_category', {}).items():
            print(f"   • {category}: {count} tickets")

        print("\n" + "="*70)
        print("✅ Example completed successfully!")
        print("="*70 + "\n")

        return result

    except Exception as e:
        print(f"\n❌ Error: {e}\n")
        return None


def example_structured_workflow():
    """Example: PRD generation with structured input"""

    print("\n" + "="*70)
    print("📝 EXAMPLE 2: Structured PRD Generation")
    print("="*70 + "\n")

    client = PRDWorkflowClient()

    # Structured input
    response = client.generate_prd_structured(
        title="AI-Powered Search Engine",
        context="Our current search functionality uses basic keyword matching. "
                "Users struggle to find relevant results. We want to implement "
                "semantic search using AI to improve search quality.",
        business_goals=[
            "Improve search result relevance by 80%",
            "Reduce time-to-find by 50%",
            "Increase user satisfaction score from 3.2 to 4.5"
        ],
        key_requirements=[
            "Semantic search using embeddings",
            "Natural language query understanding",
            "Real-time search suggestions",
            "Filter and faceted search",
            "Search analytics dashboard"
        ],
        constraints=[
            "Search response time < 200ms",
            "Support 10M+ documents",
            "Must work with existing database"
        ],
        target_users=[
            "End users searching for content",
            "Content creators analyzing search performance",
            "Admins managing search configurations"
        ],
        slack_channel="#ai-team"
    )

    run_id = response['run_id']
    print(f"✅ Workflow started! Run ID: {run_id}\n")

    # Wait for completion
    result = client.wait_for_completion(run_id, verbose=True)

    print(f"\n✅ Generated PRD for: {result['prd']['feature_name']}")
    print(f"📊 Created {result['tickets_created']} Linear tickets\n")

    return result


def example_with_human_input():
    """Example: Handling human-in-the-loop workflow"""

    print("\n" + "="*70)
    print("📝 EXAMPLE 3: Workflow with Human Input")
    print("="*70 + "\n")

    client = PRDWorkflowClient()

    # Start with auto_mode=False to enable human input prompts
    response = client.generate_prd(
        feature_request="Payment Gateway Integration",
        auto_mode=False  # Enable human input
    )

    run_id = response['run_id']
    print(f"🆔 Run ID: {run_id}\n")

    # Poll status manually
    while True:
        status = client.get_status(run_id)

        print(f"Status: {status['status']} | Progress: {status['progress_percent']}%")

        if status['status'] == 'needs_input':
            # Workflow is waiting for user input
            print(f"\n⏸️  Workflow paused!")
            print(f"📝 Prompt: {status['input_prompt']}")

            # Simulate user providing input
            user_input = input("Your input: ")

            # Submit input to resume workflow
            client.submit_input(run_id, user_input)
            print("✅ Input submitted, resuming workflow...\n")

        elif status['status'] == 'completed':
            result = client.get_result(run_id)
            print(f"\n✅ Workflow completed!")
            print(f"📄 PRD: {result['prd']['feature_name']}")
            print(f"🎫 Tickets: {result['tickets_created']}")
            break

        elif status['status'] == 'failed':
            print(f"\n❌ Workflow failed: {status.get('error')}")
            break

        time.sleep(3)


# ============================================================================
# MAIN
# ============================================================================

if __name__ == "__main__":
    import sys

    print("\n" + "="*70)
    print("🚀 PRD AUTOMATION WORKFLOW API - CLIENT EXAMPLES")
    print("="*70)

    # Check if API is running
    try:
        client = PRDWorkflowClient()
        health = client.health_check()
        print(f"\n✅ API is running: {health['status']}")
    except Exception as e:
        print(f"\n❌ Error: Cannot connect to API at {API_BASE_URL}")
        print(f"   Make sure the API server is running:")
        print(f"   python prd_workflow_api.py")
        sys.exit(1)

    # Run examples
    print("\n" + "="*70)
    print("Select an example to run:")
    print("="*70)
    print("1. Simple PRD Generation (recommended)")
    print("2. Structured PRD Generation")
    print("3. Workflow with Human Input")
    print("0. Exit")
    print("="*70)

    choice = input("\nEnter choice (1-3, or 0 to exit): ").strip()

    if choice == "1":
        example_simple_workflow()
    elif choice == "2":
        example_structured_workflow()
    elif choice == "3":
        example_with_human_input()
    elif choice == "0":
        print("👋 Goodbye!")
    else:
        print("❌ Invalid choice")
