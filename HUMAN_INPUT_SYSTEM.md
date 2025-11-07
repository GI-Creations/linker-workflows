# Human Input System for Workflow Automation

## Overview
The system now supports **human-in-the-loop** functionality, allowing workflows to pause and request user input for critical parameters like Notion page IDs, Slack channels, file paths, and multiple choice selections.

## Key Features

### 🎯 **Smart Input Types**
- **Notion Page ID**: Specialized input for Notion integration
- **Slack Channel**: Channel selection with automatic # prefix
- **File Path**: File and directory path input
- **Multiple Choice**: Dropdown-style options
- **Text Input**: General text input

### ⏸️ **Workflow Pausing**
- Workflows automatically pause when human input is required
- Frontend displays prominent input prompts
- Auto-scroll is disabled during input requests
- Clear visual indicators show workflow is waiting

### 🤖 **Auto Mode Support**
- Workflows can run in auto mode with sensible defaults
- Environment variable `WORKFLOW_AUTO_MODE=1` enables auto mode
- Fallback values for common inputs (Notion pages, Slack channels, etc.)

## Implementation

### 1. Human Input Handler (`human_input_handler.py`)

```python
from human_input_handler import (
    human_input,           # General input
    notion_page_input,     # Notion page ID
    slack_channel_input,   # Slack channel
    file_path_input,       # File paths
    choice_input          # Multiple choice
)

# Examples
notion_page = notion_page_input("Enter Notion page ID:")
slack_channel = slack_channel_input("Enter Slack channel:")
choice = choice_input("Select option:", ["A", "B", "C"])
```

### 2. Backend Integration

The backend automatically detects `HUMAN_INPUT_REQUIRED:` signals in workflow output and:
- Pauses workflow execution
- Sets status to `needs_input`
- Stores the prompt for frontend display
- Waits for user response via API

### 3. Frontend Integration

The frontend (`Terminal.js`) handles:
- Detecting `needs_input` status
- Displaying prominent input prompts
- Pausing auto-scroll
- Submitting user responses
- Resuming workflow execution

## Usage Examples

### Basic Text Input
```python
project_name = human_input(
    "What's your project name?", 
    "text", 
    "My Project"
)
```

### Notion Page Input
```python
notion_page = notion_page_input(
    "Enter Notion page ID for saving results:"
)
```

### Slack Channel Input
```python
slack_channel = slack_channel_input(
    "Which channel should receive notifications?"
)
```

### Multiple Choice
```python
analysis_type = choice_input(
    "Select analysis type:",
    ["Quick Overview", "Detailed Analysis", "Comparison"],
    "1"
)
```

### File Path Input
```python
output_file = file_path_input(
    "Where should we save the report?",
    "report.md"
)
```

## Updated Workflows

### ✅ Demo Human Input Workflow
- **ID**: `demo_human_input`
- **Purpose**: Demonstrates all input types
- **Features**: Project setup with Notion, Slack, and file integration

### ✅ PRD Automation Workflow (Updated)
- **ID**: `prd_automation`
- **Updates**: 
  - Feature request input using `human_input()`
  - Slack channel selection using `slack_channel_input()`
  - Automatic Notion database detection

### 🔄 Pending Updates
- Financial Analyzer workflow
- Podcast Creator workflow
- Research Assistant workflow

## API Endpoints

### Submit User Input
```
POST /api/workflows/{run_id}/input
{
  "input": "user response"
}
```

### Get Workflow Status
```
GET /api/workflows/status/{run_id}
```
Returns status including `needs_input` and `prompt` fields.

## Environment Variables

```bash
WORKFLOW_AUTO_MODE=1        # Enable auto mode with defaults
WORKFLOW_RUN_ALL=1          # Run all analyses automatically  
WORKFLOW_RUN_ID=<run_id>    # Pass run ID to workflows
PYTHONIOENCODING=utf-8      # UTF-8 encoding support
PYTHONUTF8=1               # Python UTF-8 mode
```

## Auto Mode Defaults

When `WORKFLOW_AUTO_MODE=1`, the system uses these defaults:

| Input Type | Default Value |
|------------|---------------|
| Notion Page | `2a2f4fd993ce801aa971cb00c5eef6a8` |
| Slack Channel | `#general` |
| File Path | `demo_input.txt` |
| Company Name | `Financial Company` |
| Knowledge Base | `My Research Papers` |
| Research Area | `general` |

## Testing

### Run Demo Workflow
1. Start backend: `python backend/workflow_api.py`
2. Start frontend: `npm start` (in frontend directory)
3. Select "Demo Human Input" workflow
4. Follow the prompts for:
   - Project name
   - Project type selection
   - Notion page ID
   - Slack channel
   - Output file path
   - Final confirmation

### Expected Behavior
- Workflow pauses at each input request
- Frontend shows prominent input prompts
- Auto-scroll is disabled during input
- User can provide input and workflow resumes
- Final report is generated with all inputs

## Benefits

### 🎯 **User Experience**
- Clear, conversational input prompts
- Visual feedback when workflow is paused
- No more hidden `input()` calls that hang workflows
- Prominent display of what input is needed

### 🔧 **Developer Experience**
- Easy-to-use input functions
- Automatic handling of auto mode
- Consistent input patterns across workflows
- No need to modify frontend for new input types

### 🚀 **System Reliability**
- Workflows can't hang on input requests
- Timeout handling for unresponsive users
- Graceful fallbacks to default values
- Clear error messages and logging

## Next Steps

1. **Update Remaining Workflows**: Convert all workflows to use the new input system
2. **Enhanced Input Types**: Add date pickers, number inputs, file uploads
3. **Input Validation**: Add client and server-side validation
4. **Input History**: Remember previous inputs for faster workflow execution
5. **Batch Input**: Allow multiple inputs to be collected at once

---

**Status**: ✅ Core system implemented and tested  
**Last Updated**: November 7, 2024  
**Version**: 1.0
