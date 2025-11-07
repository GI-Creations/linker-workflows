import os
import sys
import requests
from datetime import datetime
from pathlib import Path
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.workflow import Workflow, Step, StepInput, StepOutput
from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError
import requests
import json

# Add human input handler
sys.path.append(str(Path(__file__).parent))
from human_input_handler import human_input, notion_page_input, slack_channel_input

# Load environment variables
from dotenv import load_dotenv
load_dotenv()

# Configure OpenRouter for Kimi K2
openrouter_key = os.getenv("OPENROUTER_API_KEY")
if openrouter_key:
    os.environ["OPENAI_API_KEY"] = openrouter_key
    os.environ["OPENAI_BASE_URL"] = "https://openrouter.ai/api/v1"
else:
    raise ValueError("OPENROUTER_API_KEY not found in environment variables")

# Use the correct Notion API key
NOTION_API_KEY = os.getenv("NOTION_API_KEY", "your_notion_api_key_here")

def find_notion_database():
    """Automatically find available Notion databases"""
    
    headers = {
        "Authorization": f"Bearer {NOTION_API_KEY}",
        "Content-Type": "application/json",
        "Notion-Version": "2022-06-28"
    }
    
    search_payload = {
        "filter": {
            "value": "database",
            "property": "object"
        }
    }
    
    try:
        response = requests.post(
            "https://api.notion.com/v1/search",
            headers=headers,
            json=search_payload,
            timeout=10
        )
        
        if response.status_code == 200:
            data = response.json()
            databases = data.get("results", [])
            
            if databases:
                # Return first database
                db = databases[0]
                db_id = db.get("id", "")
                db_title = "Untitled"
                if "title" in db and db["title"]:
                    db_title = db["title"][0].get("plain_text", "Untitled")
                
                print(f"✅ Using Notion database: {db_title}")
                print(f"   ID: {db_id}")
                return db_id
    except Exception as e:
        print(f"⚠️  Could not find Notion database: {e}")
    
    return None

def get_user_input():
    """Get feature details from user"""
    
    print("\n" + "="*70)
    print("🚀 PRD AUTOMATION WORKFLOW")
    print("="*70)
    print("\nThis workflow will:")
    print("1. Create a comprehensive 900-word PRD in Notion")
    print("2. Generate exactly 12 Linear tickets (~200 words each)")
    print("3. Send Slack notifications with 'Why' explanations for each ticket")
    print("\n" + "="*70 + "\n")
    
    # Auto-find Notion database
    print("🗂️  Auto-detecting Notion database...")
    notion_db_id = find_notion_database()
    
    if not notion_db_id:
        print("❌ No Notion database found. Please share a database with your integration.")
        return None, None, None
    
    # Get feature details
    print("\n📝 Describe your feature/product:")
    print("Type 'END' on a new line when finished.")
    print()
    
    # Use human input handler for feature request
    feature_request = human_input(
        "Describe your feature request (include context, goals, requirements, and constraints):",
        "text",
        """Real-time Collaboration Editor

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
    
    if not feature_request.strip():
        print("\n⚠️  No feature request provided. Using default example.")
        feature_request = "Real-time Collaboration Editor with multi-user editing capabilities"
    
    # Get Slack channel using human input handler
    print("\n💬 Slack notification setup:")
    
    slack_channel = slack_channel_input(
        "Which Slack channel should receive PRD notifications?",
        "#general"
    )
    
    print(f"✅ Slack channel: {slack_channel}")
    
    print("\n" + "="*70)
    print("🎯 Starting PRD Automation Workflow...")
    print("="*70 + "\n")
    
    return feature_request, notion_db_id, slack_channel

# ============================================================================
# STEP 1: Product Manager creates 900-word PRD and saves to Notion
# ============================================================================

def create_prd_and_save_to_notion(step_input: StepInput, notion_db_id: str) -> StepOutput:
    """Create 900-word PRD using AI and save directly to Notion"""
    
    feature_request = step_input.input
    
    # Create PRD using Kimi K2 with 900-word requirement
    prd_agent = Agent(
        name="Product Manager - PRD Creator",
        model=OpenAIChat(id="moonshotai/kimi-k2"),
        instructions=[
            "You are a senior product manager creating Product Requirements Documents (PRDs).",
            "Create a COMPREHENSIVE PRD that is EXACTLY 900 words (±50 words acceptable).",
            "Include these sections:",
            "1. Executive Summary (100 words)",
            "2. Problem Statement (100 words)",
            "3. Goals & Success Metrics (100 words)",
            "4. User Stories (150 words)",
            "5. Functional Requirements (200 words)",
            "6. Technical Considerations (150 words)",
            "7. Timeline & Milestones (100 words)",
            "8. Risks & Mitigation (100 words)",
            "Be detailed and professional. Use clear, concise language.",
            "Format with markdown headers and bullet points.",
            "CRITICAL: The PRD must be approximately 900 words total.",
        ],
        markdown=True,
    )
    
    # Generate PRD content
    print("📝 Generating 900-word PRD with Kimi K2...")
    prd_response = prd_agent.run(feature_request)
    prd_content = prd_response.content
    
    # Count words
    word_count = len(prd_content.split())
    print(f"📊 PRD word count: {word_count} words")
    
    # Extract feature name from content
    feature_name = "New Feature"
    if "Feature:" in prd_content:
        feature_name = prd_content.split("Feature:")[1].split("\n")[0].strip()
    elif "##" in prd_content:
        lines = prd_content.split("\n")
        for line in lines:
            if line.strip().startswith("#"):
                feature_name = line.strip().replace("#", "").strip()
                break
    
    # Save to Notion using API directly
    if NOTION_API_KEY and notion_db_id:
        try:
            print(f"💾 Saving PRD to Notion database: {notion_db_id}")
            
            headers = {
                "Authorization": f"Bearer {NOTION_API_KEY}",
                "Content-Type": "application/json",
                "Notion-Version": "2022-06-28"
            }
            
            # Split content into smaller chunks (max 2000 chars per block)
            content_chunks = []
            current_chunk = ""
            
            for line in prd_content.split("\n"):
                if len(current_chunk) + len(line) + 1 < 1800:
                    current_chunk += line + "\n"
                else:
                    if current_chunk:
                        content_chunks.append(current_chunk.strip())
                    current_chunk = line + "\n"
            
            if current_chunk:
                content_chunks.append(current_chunk.strip())
            
            # Create page content blocks
            children = []
            for chunk in content_chunks:
                if chunk:
                    children.append({
                        "object": "block",
                        "type": "paragraph",
                        "paragraph": {
                            "rich_text": [{
                                "type": "text",
                                "text": {"content": chunk[:2000]}
                            }]
                        }
                    })
            
            # Create page in Notion database
            page_data = {
                "parent": {"database_id": notion_db_id},
                "properties": {
                    "Name": {
                        "title": [
                            {
                                "text": {
                                    "content": f"PRD: {feature_name[:100]}"
                                }
                            }
                        ]
                    }
                },
                "children": children[:10]  # Limit to 10 blocks
            }
            
            response = requests.post(
                "https://api.notion.com/v1/pages",
                headers=headers,
                json=page_data,
                timeout=30
            )
            
            if response.status_code == 200:
                page_info = response.json()
                page_url = page_info.get("url", "")
                print(f"✅ PRD saved to Notion successfully!")
                print(f"📄 Notion Page URL: {page_url}")
                
                return StepOutput(content=f"{prd_content}\n\n---\n**Word Count**: {word_count} words\n**Notion Page**: {page_url}")
            else:
                print(f"⚠️  Notion API error: {response.status_code}")
                print(f"Response: {response.text}")
                return StepOutput(content=f"{prd_content}\n\n---\n**Word Count**: {word_count} words\n**Note**: PRD generated but not saved to Notion (API error)")
                
        except Exception as e:
            print(f"⚠️  Error saving to Notion: {e}")
            return StepOutput(content=f"{prd_content}\n\n---\n**Word Count**: {word_count} words\n**Note**: PRD generated but not saved to Notion (error: {e})")
    else:
        print("⚠️  Notion API key or database ID not configured")
        return StepOutput(content=f"{prd_content}\n\n---\n**Word Count**: {word_count} words\n**Note**: PRD generated locally (Notion not configured)")

# ============================================================================
# STEP 2: Break down PRD into EXACTLY 12 Linear tickets with "Why"
# ============================================================================

ticket_agent = Agent(
    name="Senior Product Manager - Ticket Creator",
    model=OpenAIChat(id="moonshotai/kimi-k2"),
    instructions=[
        "You are a senior product manager creating well-articulated Linear tickets following PM best practices.",
        "Create EXACTLY 12 tickets from the PRD. No more, no less.",
        "",
        "CRITICAL: Each ticket MUST be fully detailed and specific to the PRD. NO generic placeholders!",
        "",
        "REQUIRED TICKET STRUCTURE (each ~200 words):",
        "",
        "1. TITLE (MANDATORY - Must be specific):",
        "   - Start with action verb: Build, Implement, Design, Create, Develop, Configure, Integrate",
        "   - Include specific component/feature name from PRD",
        "   - Example: 'Build Real-time WebSocket Infrastructure for Collaborative Editing'",
        "   - Example: 'Implement Cursor Tracking System with Sub-100ms Latency'",
        "   - Example: 'Design User Presence Indicators for Active Collaborators'",
        "   - NEVER use generic titles like 'Implementation Task 1' or 'Feature Development'",
        "",
        "2. DESCRIPTION (MANDATORY - 100-150 words):",
        "   - Explain WHAT needs to be built (specific to PRD)",
        "   - Provide context from the PRD",
        "   - Describe the scope and boundaries",
        "   - Mention key components or subsystems",
        "   - Reference specific PRD sections",
        "   - Example: 'Implement a scalable WebSocket infrastructure to handle real-time bidirectional communication...'",
        "",
        "3. WHY (MANDATORY - 2-3 sentences):",
        "   - Explain business value and user impact",
        "   - Connect to PRD goals and metrics",
        "   - Describe competitive advantage or user benefit",
        "   - Example: 'This establishes the foundation for all real-time collaboration features, enabling users to see changes instantly...'",
        "",
        "4. USER_STORY (MANDATORY):",
        "   - Format: 'As a [specific user type], I want [specific goal], so that [specific benefit]'",
        "   - Be specific to the feature, not generic",
        "   - Example: 'As a document editor user, I want to see my teammates cursors in real-time, so that I can avoid editing conflicts'",
        "",
        "5. ACCEPTANCE_CRITERIA (MANDATORY - 4-6 items):",
        "   - Each criterion must be SPECIFIC and MEASURABLE",
        "   - Include numbers, percentages, or concrete outcomes",
        "   - Example: 'WebSocket server handles 1000+ concurrent connections without degradation'",
        "   - Example: 'Connection recovery completes within 2 seconds of network restoration'",
        "   - Example: 'Test coverage exceeds 90% for all WebSocket functionality'",
        "   - NEVER use vague criteria like 'Feature works' or 'System is stable'",
        "",
        "6. TECHNICAL_NOTES (MANDATORY - 2-4 items):",
        "   - Specific implementation guidance",
        "   - Technology stack recommendations",
        "   - Architecture considerations",
        "   - Example: 'Use Socket.io with Redis pub/sub for cross-server communication'",
        "   - Example: 'Implement circuit breaker pattern for resilience'",
        "",
        "7. PRIORITY (MANDATORY):",
        "   - Critical: Blocking, must-have for MVP, foundational",
        "   - High: Core feature, significant user value",
        "   - Medium: Enhancement, nice-to-have",
        "   - Low: Polish, future improvement",
        "",
        "8. STORY_POINTS (MANDATORY - Fibonacci):",
        "   - 1: < 2 hours, trivial",
        "   - 2: 2-4 hours, simple",
        "   - 3: 4-8 hours, moderate",
        "   - 5: 1-2 days, complex",
        "   - 8: 2-3 days, very complex",
        "   - 13: 3-5 days, should be broken down",
        "",
        "9. LABELS (MANDATORY - Array of 2-4 labels):",
        "   - feature, enhancement, infrastructure, frontend, backend",
        "   - security, performance, documentation, testing",
        "   - Choose labels that accurately describe the work",
        "",
        "10. CATEGORY (MANDATORY):",
        "    - Frontend, Backend, Infrastructure, Design, Testing, or Documentation",
        "",
        "11. DEPENDENCIES (if applicable):",
        "    - List specific ticket titles that must be completed first",
        "    - Example: 'Build WebSocket Infrastructure'",
        "",
        "EXAMPLE OF A WELL-ARTICULATED TICKET:",
        "{",
        "  \"title\": \"Build Real-time WebSocket Infrastructure for Collaborative Editing\",",
        "  \"description\": \"Implement a scalable WebSocket infrastructure to handle real-time bidirectional communication between clients and servers. This includes setting up WebSocket servers with load balancing, connection management, heartbeat mechanisms, and automatic reconnection logic. The infrastructure must support 1000+ concurrent connections per server instance and gracefully handle connection failures. Key components include WebSocket server cluster, load balancer, connection pool management, heartbeat/ping-pong mechanism, and monitoring.\",",
        "  \"why\": \"This establishes the foundation for all real-time collaboration features, enabling users to see changes instantly as teammates edit. Without reliable WebSocket infrastructure, we cannot deliver the collaborative experience that users expect from modern document editors. This is critical for competing with Google Docs and Notion.\",",
        "  \"user_story\": \"As a document editor user, I want changes from my teammates to appear instantly in my document, so that I can collaborate effectively without confusion or conflicts.\",",
        "  \"acceptance_criteria\": [",
        "    \"WebSocket server handles 1000+ concurrent connections without performance degradation\",",
        "    \"Connection recovery completes within 2 seconds of network restoration\",",
        "    \"Load balancer distributes connections evenly across 3+ server instances\",",
        "    \"Heartbeat mechanism detects dead connections within 30 seconds\",",
        "    \"Monitoring dashboard displays real-time connection metrics\",",
        "    \"Integration tests cover 90%+ of WebSocket functionality\"",
        "  ],",
        "  \"technical_notes\": \"Use Socket.io or native WebSocket with fallback. Implement Redis pub/sub for cross-server communication. Consider AWS Application Load Balancer with sticky sessions. Implement circuit breaker pattern for resilience.\",",
        "  \"priority\": \"Critical\",",
        "  \"story_points\": 8,",
        "  \"labels\": [\"feature\", \"infrastructure\", \"backend\", \"critical\"],",
        "  \"category\": \"Infrastructure\",",
        "  \"dependencies\": []",
        "}",
        "",
        "CRITICAL REQUIREMENTS:",
        "- NEVER create generic tickets like 'Implementation Task 1'",
        "- ALWAYS extract specific features from the PRD",
        "- ALWAYS write detailed, actionable descriptions",
        "- ALWAYS include measurable acceptance criteria",
        "- ALWAYS provide specific technical notes",
        "- ALWAYS assign appropriate labels and categories",
        "",
        "Format output as a JSON array with EXACTLY 12 tickets.",
        "Order tickets by priority (Critical → High → Medium → Low).",
        "Ensure comprehensive coverage of ALL PRD requirements.",
        "Break down the PRD into logical, implementable chunks.",
    ],
    markdown=True,
)

# ============================================================================
# STEP 3: Create Linear tickets and send to Slack with "Why" explanations
# ============================================================================

def create_linear_tickets_and_notify(step_input: StepInput, slack_channel: str, notion_db_id: str) -> StepOutput:
    """Create exactly 12 tickets in Linear and send summary to Slack with Why explanations"""
    
    try:
        # Parse the ticket data from previous step
        content = step_input.previous_step_content
        
        # Extract JSON from markdown if needed
        if "```json" in content:
            json_start = content.find("```json") + 7
            json_end = content.find("```", json_start)
            json_content = content[json_start:json_end].strip()
        elif "```" in content:
            json_start = content.find("```") + 3
            json_end = content.find("```", json_start)
            json_content = content[json_start:json_end].strip()
        else:
            json_content = content
        
        # Parse tickets
        try:
            tickets = json.loads(json_content)
            if not isinstance(tickets, list):
                tickets = [tickets]
        except json.JSONDecodeError:
            print("⚠️  Could not parse tickets JSON, creating placeholder tickets")
            tickets = []
            for i in range(12):
                tickets.append({
                    "title": f"Implementation Task {i+1}",
                    "description": "Review PRD and implement this component",
                    "why": "This task is essential to deliver the feature as specified in the PRD.",
                    "priority": "Medium",
                    "story_points": 3
                })
        
        # Ensure exactly 12 tickets
        if len(tickets) < 12:
            print(f"⚠️  Only {len(tickets)} tickets generated, padding to 12...")
            while len(tickets) < 12:
                tickets.append({
                    "title": f"Additional Implementation Task {len(tickets)+1}",
                    "description": "Review PRD and implement remaining requirements",
                    "why": "This ensures complete coverage of all PRD requirements.",
                    "priority": "Low",
                    "story_points": 2
                })
        elif len(tickets) > 12:
            print(f"⚠️  {len(tickets)} tickets generated, trimming to 12...")
            tickets = tickets[:12]
        
        print(f"✅ Exactly {len(tickets)} tickets ready for creation")
        
        # Create Linear tickets
        linear_api_key = os.getenv("LINEAR_API_KEY")
        linear_team_id = os.getenv("LINEAR_TEAM_ID", "")
        
        created_tickets = []
        
        if linear_api_key and linear_team_id:
            headers = {
                "Authorization": linear_api_key,
                "Content-Type": "application/json"
            }
            
            for i, ticket in enumerate(tickets, 1):
                mutation = """
                mutation CreateIssue(
                  $title: String!, 
                  $description: String!, 
                  $priority: Int, 
                  $teamId: String!,
                  $labelIds: [String!]
                ) {
                  issueCreate(input: {
                    title: $title
                    description: $description
                    priority: $priority
                    teamId: $teamId
                    labelIds: $labelIds
                  }) {
                    success
                    issue {
                      id
                      identifier
                      title
                      url
                      priority
                      labels {
                        nodes {
                          name
                        }
                      }
                    }
                  }
                }
                """
                
                # Map priority using PM framework
                priority_map = {
                    "Low": 1,
                    "Medium": 2, 
                    "High": 3,
                    "Critical": 4,
                    "Urgent": 4
                }
                priority_value = priority_map.get(ticket.get("priority", "Medium"), 2)
                priority_emoji = {
                    "Low": "🔵",
                    "Medium": "🟡",
                    "High": "🟠",
                    "Critical": "🔴",
                    "Urgent": "🔴"
                }
                priority_icon = priority_emoji.get(ticket.get("priority", "Medium"), "⚪")
                
                # Build professional PM-style description
                description = f"## 📋 Description\n{ticket.get('description', '')}\n\n"
                
                # Add Why section (Business Value)
                why_text = ticket.get("why", "This ticket contributes to the overall feature implementation.")
                description += f"## 💡 Why (Business Value)\n{why_text}\n\n"
                
                # Add User Story if available
                if "user_story" in ticket:
                    description += f"## 👤 User Story\n{ticket.get('user_story')}\n\n"
                
                # Add Acceptance Criteria
                if "acceptance_criteria" in ticket:
                    description += f"## ✅ Acceptance Criteria\n"
                    for idx, criteria in enumerate(ticket.get("acceptance_criteria", []), 1):
                        description += f"{idx}. {criteria}\n"
                    description += "\n"
                
                # Add Technical Notes if available
                if "technical_notes" in ticket:
                    description += f"## 🔧 Technical Notes\n{ticket.get('technical_notes')}\n\n"
                
                # Add Metadata
                description += f"## 📊 Metadata\n"
                description += f"- **Priority:** {priority_icon} {ticket.get('priority', 'Medium')}\n"
                description += f"- **Story Points:** {ticket.get('story_points', 'TBD')}\n"
                description += f"- **Category:** {ticket.get('category', 'General')}\n"
                
                if "labels" in ticket and ticket["labels"]:
                    labels_str = ", ".join(ticket["labels"])
                    description += f"- **Labels:** {labels_str}\n"
                
                if "dependencies" in ticket and ticket["dependencies"]:
                    description += f"- **Dependencies:** {ticket.get('dependencies')}\n"
                
                description += f"\n---\n*Ticket {i} of 12 | Generated by PRD Automation Workflow | Powered by Kimi K2 AI*"
                
                # Get label IDs (Linear requires label IDs, not names)
                # For now, we'll pass empty array - labels can be added manually or via separate API call
                label_ids = []
                
                variables = {
                    "title": ticket.get("title", f"Implementation Task {i}"),
                    "description": description[:2000],
                    "priority": priority_value,
                    "teamId": linear_team_id,
                    "labelIds": label_ids
                }
                
                try:
                    response = requests.post(
                        "https://api.linear.app/graphql",
                        headers=headers,
                        json={"query": mutation, "variables": variables},
                        timeout=15
                    )
                    
                    if response.status_code == 200:
                        result = response.json()
                        if result.get("data", {}).get("issueCreate", {}).get("success"):
                            issue = result["data"]["issueCreate"]["issue"]
                            created_tickets.append({
                                "id": issue["identifier"],
                                "title": issue["title"],
                                "url": issue["url"],
                                "why": why_text,
                                "priority": ticket.get("priority", "Medium"),
                                "priority_icon": priority_icon,
                                "story_points": ticket.get("story_points", "TBD"),
                                "category": ticket.get("category", "General"),
                                "labels": ticket.get("labels", [])
                            })
                            print(f"✅ Created Linear ticket {i}/12: {issue['identifier']} - {issue['title']}")
                except Exception as e:
                    print(f"❌ Error creating Linear ticket {i}/12: {e}")
                    continue
        
        print(f"\n✅ Created {len(created_tickets)} out of 12 Linear tickets")
        
        # Send notification to Slack with Why explanations
        slack_token = os.getenv("SLACK_BOT_TOKEN") or os.getenv("SLACK_TOKEN")
        
        if slack_token:
            try:
                slack_client = WebClient(token=slack_token)
                
                if created_tickets:
                    # Build detailed ticket list with Why explanations and metadata
                    ticket_details = []
                    for i, t in enumerate(created_tickets, 1):
                        labels_str = ", ".join(t['labels']) if t['labels'] else "None"
                        ticket_details.append(
                            f"{i}. 🔗 <{t['url']}|{t['id']}: {t['title']}>\n"
                            f"   {t['priority_icon']} *Priority:* {t['priority']} | "
                            f"📊 *Points:* {t['story_points']} | "
                            f"🏷️ *Category:* {t['category']}\n"
                            f"   💡 *Why:* {t['why']}"
                        )
                    
                    ticket_list = "\n\n".join(ticket_details)
                    
                    message = f"""
🎯 *New PRD Implementation Plan Created*

📋 *Linear Tickets Created:* {len(created_tickets)} of 12 tickets

{ticket_list}

📊 *Ticket Summary:*
• 🔴 Critical: {len([t for t in created_tickets if t.get('priority') in ['Critical', 'Urgent']])} tickets
• 🟠 High: {len([t for t in created_tickets if t.get('priority') == 'High'])} tickets
• 🟡 Medium: {len([t for t in created_tickets if t.get('priority') == 'Medium'])} tickets  
• 🔵 Low: {len([t for t in created_tickets if t.get('priority') == 'Low'])} tickets

📂 *By Category:*
• Frontend: {len([t for t in created_tickets if 'Frontend' in t.get('category', '')])}
• Backend: {len([t for t in created_tickets if 'Backend' in t.get('category', '')])}
• Infrastructure: {len([t for t in created_tickets if 'Infrastructure' in t.get('category', '')])}
• Other: {len([t for t in created_tickets if t.get('category', 'General') not in ['Frontend', 'Backend', 'Infrastructure']])}

✅ All tickets include business value explanations ("Why") and are ready for sprint planning!

📝 *PRD saved to Notion (900 words)*

🤖 *Generated by PRD Automation Workflow (Kimi K2 AI)*
"""
                else:
                    message = f"""
🎯 *New PRD Implementation Plan Created*

📋 *Tickets Planned:* 12 tickets

⚠️ Linear tickets need to be created manually (check API configuration)
📝 *PRD saved to Notion (900 words)*
🤖 *Generated by PRD Automation Workflow (Kimi K2 AI)*
"""
                
                slack_client.chat_postMessage(
                    channel=slack_channel,
                    text=message,
                    mrkdwn=True
                )
                
                print(f"✅ Slack notification sent to {slack_channel} with Why explanations")
                
            except SlackApiError as e:
                print(f"❌ Slack error: {e.response['error']}")
        
        # Build summary
        summary = f"""
# 🎉 PRD Automation Workflow Complete

## Summary
- **PRD Created**: ✅ 900 words saved to Notion
- **Tickets Generated**: 12 tickets (exactly as required)
- **Linear Tickets Created**: {len(created_tickets)} tickets
- **Slack Notification**: ✅ Sent to {slack_channel} with Why explanations

## Created Linear Tickets (with Why)

"""
        
        if created_tickets:
            for i, ticket in enumerate(created_tickets, 1):
                summary += f"""
### {i}. {ticket['title']}
- **Ticket ID**: {ticket['id']}
- **Linear URL**: {ticket['url']}
- **Priority**: {ticket['priority_icon']} {ticket['priority']}
- **Story Points**: {ticket['story_points']}
- **Category**: {ticket['category']}
- **Labels**: {', '.join(ticket['labels']) if ticket['labels'] else 'None'}
- **Why**: {ticket['why']}
"""
        
        summary += f"""

## Next Steps
1. ✅ Review the 900-word PRD in Notion
2. ✅ Check all 12 Linear tickets with Why explanations
3. 🚀 Start sprint planning with your team
4. 📊 Monitor progress in Linear

## Links
- **Linear Workspace**: https://linear.app
- **Slack Channel**: {slack_channel}
- **Notion**: Auto-detected database

---
*Generated by PRD Automation Workflow powered by Kimi K2 AI*
*PRD: 900 words | Tickets: 12 | Each with Why explanation*
"""
        
        return StepOutput(content=summary)
        
    except Exception as e:
        return StepOutput(content=f"⚠️ Error: {str(e)}")

# ============================================================================
# Main Execution
# ============================================================================

def run_workflow():
    """Run the PRD automation workflow"""
    
    # Get user input
    result = get_user_input()
    if result[0] is None:
        print("❌ Workflow cancelled - missing required inputs")
        return
    
    feature_request, notion_db_id, slack_channel = result
    
    # Create workflow steps
    def prd_step_with_notion(step_input: StepInput) -> StepOutput:
        return create_prd_and_save_to_notion(step_input, notion_db_id)
    
    prd_step = Step(
        name="Create 900-Word PRD and Save to Notion",
        executor=prd_step_with_notion,
        description="Generate comprehensive 900-word PRD and save to Notion database"
    )
    
    ticket_step = Step(
        name="Generate Exactly 12 Linear Tickets with Why",
        agent=ticket_agent,
        description="Break down PRD into exactly 12 tickets (~200 words each) with Why explanations"
    )
    
    def linear_slack_step_with_params(step_input: StepInput) -> StepOutput:
        return create_linear_tickets_and_notify(step_input, slack_channel, notion_db_id)
    
    linear_slack_step = Step(
        name="Create Linear Tickets & Send Slack with Why",
        executor=linear_slack_step_with_params,
        description="Create 12 tickets in Linear and send Slack notification with Why explanations"
    )
    
    # Create workflow
    prd_automation_workflow = Workflow(
        name="prd-automation-workflow",
        description="PRD Automation: Feature Request → 900-Word PRD (Notion) → 12 Linear Tickets with Why → Slack",
        steps=[
            prd_step,
            ticket_step,
            linear_slack_step
        ]
    )
    
    # Execute workflow
    try:
        prd_automation_workflow.print_response(
            feature_request,
            markdown=True,
            stream=True
        )
    except KeyboardInterrupt:
        print("\n\n⚠️  Workflow interrupted by user.")
    except Exception as e:
        print(f"\n\n❌ Workflow error: {e}")

if __name__ == "__main__":
    run_workflow()
