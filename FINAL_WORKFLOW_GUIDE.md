# 🚀 PM Automation Workflow - Final Version Guide

**Complete Interactive Workflow**: Feature Request → PRD (Notion) → Linear Tickets → Slack

---

## ✨ What This Workflow Does

### Step-by-Step Process

1. **📝 Asks for Notion Database ID** - You provide your Notion database ID
2. **🎯 Asks for Feature Details** - You describe your feature/product
3. **💬 Asks for Slack Channel** - You specify where to send notifications
4. **🤖 Generates PRD** - AI creates comprehensive PRD using Kimi K2
5. **💾 Saves to Notion** - PRD automatically saved to your Notion database
6. **🎫 Creates Linear Tickets** - Breaks down into max 12 tickets (~200 words each)
7. **📱 Sends Slack Notification** - Team notified with clickable ticket links

---

## 🚀 Quick Start

### Run the Interactive Workflow

```bash
python pm_automation_final.py
```

### What You'll Be Asked

#### 1. Notion Database ID
```
🗂️  STEP 1: Share your Notion Database ID
----------------------------------------------------------------------
Example: 2a1f4fd993ce809eb41be3bdb9e0253f
(You can find this in your Notion database URL)

Enter your Notion Database ID: 
```

**How to find your Notion Database ID:**
1. Open your Notion database
2. Click "Share" → "Copy link"
3. Extract the ID from the URL:
   - URL: `https://notion.so/workspace/2a1f4fd993ce809eb41be3bdb9e0253f?v=...`
   - ID: `2a1f4fd993ce809eb41be3bdb9e0253f`

#### 2. Feature Description
```
📝 STEP 2: Describe your feature/product
----------------------------------------------------------------------
Provide details about your feature request.
Type 'END' on a new line when finished.
```

**Example Input:**
```
Feature: AI-Powered Code Review

Context: Our team spends hours manually reviewing code

Business Goals:
- Reduce review time by 70%
- Improve code quality
- Provide instant feedback

Key Requirements:
1. Automated code analysis
2. Security vulnerability detection
3. Performance optimization suggestions
4. GitHub/GitLab integration
5. Custom rule configuration

Constraints:
- Multi-language support required
- False positive rate < 5%
- CI/CD integration

END
```

#### 3. Slack Channel
```
💬 STEP 3: Slack notification channel
----------------------------------------------------------------------
Which Slack channel should receive the notification?
(Leave empty to use default from .env)

Slack channel (e.g., #general): 
```

---

## 📋 Complete Example Session

```bash
$ python pm_automation_final.py

======================================================================
🚀 PM AUTOMATION WORKFLOW - INTERACTIVE MODE
======================================================================

This workflow will:
1. Create a comprehensive PRD in Notion
2. Generate up to 12 Linear tickets (~200 words each)
3. Send a Slack notification with clickable ticket links

======================================================================

🗂️  STEP 1: Share your Notion Database ID
----------------------------------------------------------------------
Example: 2a1f4fd993ce809eb41be3bdb9e0253f
(You can find this in your Notion database URL)

Enter your Notion Database ID: 2a1f4fd993ce809eb41be3bdb9e0253f
✅ Notion Database ID: 2a1f4fd9-93ce-809e-b41b-e3bdb9e0253f

📝 STEP 2: Describe your feature/product
----------------------------------------------------------------------
Provide details about your feature request.
Type 'END' on a new line when finished.

Feature: Real-time Collaboration Editor

Context: Users want Google Docs-like collaboration

Goals:
- Increase engagement by 50%
- Enable team collaboration
- Compete with Google Docs

Requirements:
1. Multi-user editing
2. Real-time sync
3. Cursor tracking
4. Conflict resolution
5. Version history

END

💬 STEP 3: Slack notification channel
----------------------------------------------------------------------
Which Slack channel should receive the notification?
(Leave empty to use default from .env)

Slack channel (e.g., #general): #product-updates
✅ Slack channel: #product-updates

======================================================================
🎯 Starting PM Automation Workflow...
======================================================================

📝 Generating PRD content with Kimi K2...
💾 Saving PRD to Notion database: 2a1f4fd9-93ce-809e-b41b-e3bdb9e0253f
✅ PRD saved to Notion successfully!
📄 Notion Page URL: https://notion.so/workspace/...

✅ Created Linear ticket: FIR-132 - WebSocket Infrastructure Setup
✅ Created Linear ticket: FIR-133 - Real-time Sync Engine
✅ Created Linear ticket: FIR-134 - Cursor Tracking System
...

✅ Slack notification sent to #product-updates

🎉 PM Automation Workflow Complete
```

---

## 🎯 Key Features

### ✅ **Notion Integration**
- **Automatic ID Formatting**: Converts your ID to proper UUID format
- **Direct API Integration**: Saves PRD content directly to Notion
- **New Page Creation**: Creates a new page for each PRD
- **Proper Content Chunking**: Handles Notion's character limits

### ✅ **User-Friendly Input**
- **Step-by-Step Prompts**: Clear instructions for each input
- **Example Formats**: Shows exactly what to enter
- **Fallback to .env**: Uses defaults when available
- **Error Handling**: Helpful messages if something goes wrong

### ✅ **Complete Automation**
- **PRD Generation**: AI-powered with Kimi K2
- **Notion Storage**: Automatic save to your database
- **Linear Tickets**: Up to 12 tickets with full details
- **Slack Notifications**: Team notified with clickable links

---

## 📊 What You Get

### 1. PRD in Notion ✅
- **Saved to your database**: Using the ID you provided
- **Professional structure**: Overview, Problem, Goals, Requirements
- **Concise format**: Under 1500 characters (Notion-friendly)
- **New page every time**: No overwriting existing PRDs

### 2. Linear Tickets ✅
- **Maximum 12 tickets**: Focused on highest priorities
- **~200 words each**: Detailed but concise
- **Full details**: Description, acceptance criteria, story points, priority
- **Actual URLs**: Direct links to each ticket

### 3. Slack Notification ✅
- **Sent to your channel**: The one you specified
- **Clickable ticket links**: Direct access to Linear
- **Priority breakdown**: High/Medium/Low statistics
- **Notion reference**: Link to database ID

---

## 🔧 Configuration

### Required Environment Variables

```bash
# .env file

# OpenRouter (for Kimi K2)
OPENROUTER_API_KEY=sk-or-v1-...

# Notion
NOTION_API_KEY=ntn_...
NOTION_DATABASE_ID=2a1f4fd993ce809eb41be3bdb9e0253f  # Optional default

# Linear
LINEAR_API_KEY=lin_api_...
LINEAR_TEAM_ID=37c0950a-b13d-497f-9209-9f9365d9bcb9

# Slack
SLACK_BOT_TOKEN=xoxb-...
SLACK_CHANNEL=#general  # Optional default
```

---

## 🎨 Example Outputs

### Notion PRD
```markdown
# Feature: Real-time Collaboration Editor

## Overview
Transform our single-user document editor into a collaborative workspace 
supporting multiple simultaneous users with real-time synchronization, 
cursor tracking, and conflict resolution capabilities.

## Problem
Our current editor only supports single-user editing, forcing teams to 
work sequentially on documents. This creates version conflicts and 
bottlenecks.

## Goals
• Increase daily user engagement by 50%
• Enable seamless team collaboration on shared documents
• Compete directly with Google Docs and Notion
• Support 50 concurrent users per document
• Achieve sub-100ms latency for all collaborative operations

## Key Requirements
• Real-time simultaneous multi-user editing
• Live cursor tracking and user presence indicators
• Conflicting edit resolution system
• Offline editing with automatic sync on reconnection
• Comments and suggestions functionality
• Version history with change tracking
• Mobile app support (iOS/Android)
• Integration with existing document format
```

### Linear Tickets Created
```
FIR-132: WebSocket Infrastructure Setup
FIR-133: Real-time Sync Engine Implementation
FIR-134: Cursor Tracking and Presence System
FIR-135: Conflict Resolution Algorithm
FIR-136: Offline Mode and Sync
FIR-137: Comments and Suggestions Feature
FIR-138: Version History System
FIR-139: Mobile App Integration
FIR-140: Performance Optimization
FIR-141: Security and Access Control
FIR-142: Testing and QA Suite
FIR-143: Documentation and Training
```

### Slack Message
```
🎯 New PRD Implementation Plan Created

📋 Linear Tickets Created: 12 tickets

🔗 <https://linear.app/firmi/issue/FIR-132|FIR-132: WebSocket Infrastructure Setup>
🔗 <https://linear.app/firmi/issue/FIR-133|FIR-133: Real-time Sync Engine Implementation>
🔗 <https://linear.app/firmi/issue/FIR-134|FIR-134: Cursor Tracking and Presence System>
🔗 <https://linear.app/firmi/issue/FIR-135|FIR-135: Conflict Resolution Algorithm>
🔗 <https://linear.app/firmi/issue/FIR-136|FIR-136: Offline Mode and Sync>
🔗 <https://linear.app/firmi/issue/FIR-137|FIR-137: Comments and Suggestions Feature>
🔗 <https://linear.app/firmi/issue/FIR-138|FIR-138: Version History System>
🔗 <https://linear.app/firmi/issue/FIR-139|FIR-139: Mobile App Integration>
🔗 <https://linear.app/firmi/issue/FIR-140|FIR-140: Performance Optimization>
🔗 <https://linear.app/firmi/issue/FIR-141|FIR-141: Security and Access Control>
🔗 <https://linear.app/firmi/issue/FIR-142|FIR-142: Testing and QA Suite>
🔗 <https://linear.app/firmi/issue/FIR-143|FIR-143: Documentation and Training>

📊 Ticket Summary:
• High Priority: 5 tickets
• Medium Priority: 5 tickets
• Low Priority: 2 tickets

✅ All tickets are ready for sprint planning! Click any link above to view details.

📝 PRD saved to Notion database: 2a1f4fd9-93ce-809e-b41b-e3bdb9e0253f

🤖 Generated by PM Automation Workflow (Kimi K2 AI)
```

---

## 🔍 Troubleshooting

### Issue: "Could not find database with ID"

**Cause**: Notion database ID format incorrect or database not shared

**Solution**:
1. Check the database ID format (should be 32 characters)
2. Make sure the database is shared with your Notion integration
3. Verify the integration has write permissions

### Issue: "Linear tickets not created"

**Cause**: Missing `LINEAR_TEAM_ID` in .env

**Solution**:
1. Run `python test_linear_teams.py` to find your team ID
2. Add `LINEAR_TEAM_ID=...` to your .env file
3. Restart the workflow

### Issue: "Slack notification failed"

**Cause**: Bot not in channel or missing permissions

**Solution**:
1. Invite bot to channel: `/invite @YourBot`
2. Verify bot has `chat:write` permission
3. Check `SLACK_BOT_TOKEN` is correct

---

## ✅ Success Checklist

Your workflow is working correctly when:

- [x] **Notion Database ID accepted** and formatted
- [x] **Feature request collected** from user input
- [x] **Slack channel specified** or default used
- [x] **PRD generated** by Kimi K2 AI
- [x] **PRD saved to Notion** (new page created)
- [x] **12 Linear tickets created** with actual URLs
- [x] **Slack notification sent** with clickable links
- [x] **Complete summary displayed** with all details

---

## 🎉 Benefits

### Time Savings
- **Manual PRD creation**: 2-4 hours → **2 minutes**
- **Ticket breakdown**: 1-2 hours → **Automated**
- **Team notification**: 15 minutes → **Instant**
- **Total time saved**: **3-6 hours per feature**

### Quality Improvements
- **Consistent PRD format**: Every time
- **Comprehensive tickets**: AI-powered breakdown
- **Proper prioritization**: Based on business goals
- **Complete documentation**: Notion + Linear + Slack

### Team Collaboration
- **Instant visibility**: Slack notifications
- **Easy access**: Clickable Linear links
- **Centralized docs**: Notion database
- **Sprint-ready**: Tickets with story points

---

## 🚀 Ready to Use

The **PM Automation Workflow - Final Version** is now complete and ready for production use!

### Run it now:
```bash
python pm_automation_final.py
```

### What happens:
1. ✅ You provide Notion database ID
2. ✅ You describe your feature
3. ✅ You specify Slack channel
4. ✅ AI generates comprehensive PRD
5. ✅ PRD saved to your Notion database
6. ✅ Linear tickets created with URLs
7. ✅ Team notified via Slack

**🎯 Complete automation from feature idea to sprint-ready tickets in under 2 minutes!**

---

**Status**: ✅ PRODUCTION READY  
**Version**: Final (v1.0)  
**Last Updated**: November 5, 2025  
**Powered by**: Kimi K2 AI via OpenRouter
