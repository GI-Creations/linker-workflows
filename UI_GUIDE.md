# Linker Workflows - Complete UI Guide

## 🚀 Quick Start (2 Steps)

### Step 1: Start the Backend
```bash
cd backend
python workflow_api.py
```
Backend will run on: **http://localhost:8001**

### Step 2: Start the Frontend
```bash
cd frontend
npm install    # First time only
npm start
```
UI will open at: **http://localhost:3000**

---

## 📋 What You Get

### ✅ Transparent Terminal-Style Interface
- **Real-time logs** - See every step as it executes
- **Color-coded output** - Easy to identify success, errors, warnings
- **Timestamps** - Track when each operation occurs
- **Progress bars** - Visual indication of completion

### ✅ Human-in-the-Loop Approval
- Workflows **automatically pause** when human input is needed
- Clear prompts explain what approval is needed
- Quick action buttons (Yes/No) or custom text input
- Workflow **resumes automatically** after your response

### ✅ Full Process Transparency
Every action is visible:
- API calls being made
- Files being read/written
- Data being processed
- Decisions being made
- Errors and warnings

### ✅ Knowledge Base Management
- View existing knowledge bases
- Create new knowledge bases
- See document counts and paths
- Understand how workflows use them

---

## 🎨 UI Components

### 1. Workflow Selector
**Location:** Home screen

**Features:**
- Grid of 7 available workflows
- Each card shows:
  - Icon and name
  - Category (Research, Finance, HR, etc.)
  - Description
  - Color coding
- Click any card to execute that workflow

**Workflows Available:**
1. 🔬 Research Assistant
2. 💰 Financial Analyzer
3. 📊 Pitch Deck Analyzer
4. 📋 HR Resume Screener
5. 🎙️ Podcast Creator
6. 📈 Sector Analyzer
7. 📝 PRD Automation

### 2. Terminal Execution View
**Location:** After selecting a workflow

**Features:**

**Header Section:**
- Workflow name and description
- Current status badge (Running, Completed, Failed, Paused)
- Start execution button

**Progress Bar:**
- Visual progress (0-100%)
- Real-time updates
- Animated when running
- Shows duration timer

**Terminal Output:**
- Scrollable log area (600px height)
- Auto-scrolls to bottom (but stops if you scroll up manually)
- Color-coded log entries:
  - 🔵 **Blue** - Headers and stage names
  - 🟢 **Green** - Success messages
  - 🔴 **Red** - Errors
  - 🟡 **Yellow** - Warnings and input requests
  - ⚪ **White** - Standard logs
  - ⚫ **Gray** - System messages and timestamps

**User Input Section** (appears when paused):
- Highlighted prompt explaining what's needed
- Text input field
- Submit button
- Quick action buttons (Yes/No)

**Footer:**
- Back to workflows button
- Run again button (after completion)

### 3. Knowledge Base Manager
**Location:** Click "Knowledge Bases" button

**Features:**

**Existing Knowledge Bases:**
- Grid view of all knowledge bases
- Each card shows:
  - Name and description
  - Directory path
  - File count
  - Status indicator (active/inactive)
- Action buttons: View, Edit, Add Files

**Create New Knowledge Base:**
- Click "+ Create New" button
- Form fields:
  - Name (required)
  - Description (required)
  - Directory path (required)
- Validation and submission

**Instructions Panel:**
- Step-by-step guide on how to use knowledge bases
- Supported file formats (PDF, TXT, MD, DOCX, CSV, JSON)

---

## 🔄 Workflow Execution Flow

### Phase 1: Initialization
1. Click workflow card
2. Navigate to terminal view
3. Review workflow details
4. Click "Start Execution"

**What you see:**
```
[12:00:00] Starting workflow: Research Assistant
[12:00:01] Run ID: abc12345
[12:00:02] Workflow started successfully
[12:00:02] ======================================================================
```

### Phase 2: Execution
Workflow runs through stages:
- **Stage 1: Setup** - Loading configuration, checking paths
- **Stage 2: Execution** - Running main workflow logic
- **Stage 3: Processing** - Analyzing data, calling APIs
- **Stage 4: Completion** - Saving results, generating outputs

**What you see:**
```
[12:00:03] 🔧 Initializing Research Assistant...
[12:00:04] ✓ Workflow file: research_paper_assistant.py
[12:00:05] ✓ Working directory: C:\Users\...\Linker0511
[12:00:06] ⚙️  STAGE 2: EXECUTION
[12:00:07]    ✓ Process started (PID: 12345)
[12:00:08]    Loading knowledge base...
[12:00:10]    Found 150 documents
[12:00:12]    Processing query...
```

### Phase 3: Human Approval (if needed)
Workflow pauses automatically when approval needed.

**What you see:**
```
[12:05:30] ======================================================================
[12:05:30] ⏸️  WORKFLOW PAUSED - USER INPUT REQUIRED
[12:05:30] Do you want to proceed with analyzing 50 research papers?
```

**Input area appears with:**
- Prominent yellow/orange box
- Question/prompt text
- Input field
- Submit button
- Yes/No quick buttons

**After you respond:**
```
[12:06:15] User Response: yes
[12:06:15] Resuming workflow execution...
[12:06:16] Proceeding with analysis...
```

### Phase 4: Completion
Workflow finishes and shows summary.

**What you see:**
```
[12:10:45] ✅ STAGE 4: COMPLETION
[12:10:45]    ✓ Workflow finished (Exit code: 0)
[12:10:45]    ✓ Duration: 5m 15s
[12:10:45]    ✓ Output file: research_analysis_20250107.md
[12:10:45] ======================================================================
[12:10:45] 🎉 Workflow completed successfully!
[12:10:45]
[12:10:45] SUMMARY:
[12:10:45] Analyzed 50 research papers
[12:10:45] Generated comprehensive report
[12:10:45] Saved to: ./reports/research_analysis_20250107.md
```

---

## 🎯 Key Features in Detail

### Real-Time Logs
- **Poll interval:** 2 seconds
- **Auto-scroll:** Enabled by default, disabled when you scroll up
- **Timestamps:** Every log entry has exact time
- **Persistent:** Logs remain visible after completion
- **Copyable:** Select and copy any text from terminal

### Human Approval System
**When triggered:**
- Critical decisions (e.g., "Analyze 100 files?")
- Confirmations (e.g., "Save to Notion?")
- Choices (e.g., "Which analysis type?")

**How it works:**
1. Workflow calls `input()` in Python
2. Backend detects it needs user input
3. Backend returns `status: 'needs_input'`
4. Frontend stops polling
5. Frontend shows input UI
6. User provides response
7. Frontend sends response to backend
8. Backend feeds input to workflow
9. Workflow continues
10. Frontend resumes polling

**Input types:**
- Text input - For custom responses
- Yes/No buttons - For binary choices
- Quick actions - Pre-defined options

### Progress Tracking
**How progress is calculated:**
- Backend tracks progress based on workflow stages
- Keywords in logs trigger progress updates:
  - "loading", "initializing" → +5% (max 60%)
  - "parsing", "analyzing" → +5% (max 80%)
  - "generating", "saving" → +5% (max 95%)
  - Completion → 100%

**Visual indicators:**
- Progress bar with animated gradient
- Percentage text
- Duration timer
- Status badge

### Error Handling
**What happens on error:**
1. Status changes to "failed"
2. Red error message appears in terminal
3. Error details shown
4. Polling stops
5. "Run Again" button appears

**Error visibility:**
- Full error messages displayed
- Stack traces shown (if available)
- Suggestions for fixes (if available)

---

## 🛠️ Technical Details

### Frontend Stack
- **React 18** - UI framework
- **Axios** - HTTP client
- **CSS3** - Styling (no frameworks)
- **Vanilla JS** - No additional libraries

### API Integration
**Endpoints used:**
- `POST /api/workflows/run` - Start workflow execution
- `GET /api/workflows/status/{run_id}` - Poll for updates
- `POST /api/workflows/{run_id}/input` - Send user input

**Polling mechanism:**
```javascript
// Polls every 2 seconds
setInterval(async () => {
  const response = await axios.get(`${API_URL}/api/workflows/status/${runId}`);
  // Process logs, update progress, check status
}, 2000);
```

### State Management
**Main states:**
- `logs[]` - Array of log entries
- `status` - Current workflow status
- `progress` - 0-100 percentage
- `runId` - Unique workflow run identifier
- `userInput` - Current user input text
- `prompt` - Current prompt for user

**Status values:**
- `idle` - Not started
- `running` - Currently executing
- `completed` - Finished successfully
- `failed` - Encountered error
- `needs_input` - Waiting for user response

---

## 🎨 Customization

### Colors
The UI uses a dark theme with accent colors:
- **Primary:** `#00d9ff` (Cyan) - Headers, links, highlights
- **Success:** `#00ff88` (Green) - Success messages, completion
- **Error:** `#ff4444` (Red) - Errors, failures
- **Warning:** `#ffbb00` (Yellow) - Warnings, user input
- **Background:** `#0a0e27` (Dark blue) - Main background
- **Surface:** `#1a1f3a` - Cards, panels

### Modify in CSS files:
- `App.css` - Global styles and button styles
- `Terminal.css` - Terminal-specific styles
- `WorkflowSelector.css` - Workflow grid styles
- `KnowledgeBaseManager.css` - Knowledge base styles

### Environment Variables
Create `.env` in frontend folder:
```env
REACT_APP_API_URL=http://localhost:8001
```

---

## 📱 Responsive Design

### Desktop (> 768px)
- Multi-column workflow grid (3-4 columns)
- Full-width terminal (1600px max)
- Side-by-side layouts

### Tablet (768px)
- 2-column workflow grid
- Adjusted terminal height
- Stacked layouts

### Mobile (< 768px)
- Single column workflow grid
- Compact terminal (400px height)
- Vertical layouts
- Touch-optimized buttons

---

## 🐛 Troubleshooting

### Issue: Logs not appearing
**Cause:** Backend not returning logs
**Solution:**
1. Check backend terminal for output
2. Verify workflow is actually running
3. Check backend code has print statements

### Issue: User input not working
**Cause:** Backend not receiving input
**Solution:**
1. Check browser Network tab for POST request
2. Verify backend endpoint is receiving data
3. Check CORS settings in backend

### Issue: Auto-scroll annoying
**Cause:** You scrolled up but it keeps scrolling down
**Solution:**
- The UI detects when you scroll up manually
- Auto-scroll disables automatically
- Scroll to bottom to re-enable

### Issue: Progress stuck
**Cause:** Backend not updating progress
**Solution:**
1. Check backend logs have progress keywords
2. Workflow may be running but not logging
3. Wait - some operations are genuinely slow

### Issue: "Lost connection" error
**Cause:** Backend crashed or network issue
**Solution:**
1. Check if backend is still running
2. Restart backend: `python backend/workflow_api.py`
3. Refresh frontend page

---

## 🚦 Best Practices

### For Users
1. **Read the logs** - They tell you exactly what's happening
2. **Don't refresh mid-execution** - You'll lose the run
3. **Respond promptly** - Workflows can't proceed without your input
4. **Check backend terminal** - Additional debugging info there

### For Developers
1. **Add descriptive logs** - Users see everything
2. **Use clear prompts** - Users need to understand what you're asking
3. **Handle errors gracefully** - Show helpful error messages
4. **Test human input** - Ensure prompts are clear

---

## 📊 Example Session

**1. User clicks "Research Assistant" workflow**

**2. Terminal shows:**
```
[14:30:00] Starting workflow: Research Assistant
[14:30:01] Run ID: abc12345
[14:30:02] Workflow started successfully
[14:30:02] ======================================================================
[14:30:03] 🔧 Initializing Research Assistant...
[14:30:04] ✓ Loading knowledge base from ./papers
[14:30:05] ✓ Found 150 research papers
[14:30:06] ⚙️  STAGE 2: EXECUTION
[14:30:07] 📚 Loading documents into vector store...
[14:30:15] ✓ Processed 150 documents
[14:30:16] 🔍 Searching for relevant papers...
[14:30:20] ✓ Found 25 relevant papers
```

**3. Workflow pauses:**
```
[14:30:21] ======================================================================
[14:30:21] ⏸️  WORKFLOW PAUSED - USER INPUT REQUIRED
[14:30:21] Found 25 relevant papers. Do you want to:
[14:30:21] 1. Analyze all 25 papers
[14:30:21] 2. Show top 10 only
[14:30:21] Please enter 1 or 2:
```

**4. User types "1" and clicks Submit**

**5. Terminal continues:**
```
[14:31:05] User Response: 1
[14:31:05] Resuming workflow execution...
[14:31:06] 📊 Analyzing all 25 papers...
[14:31:10] ✓ Paper 1/25: Understanding Deep Learning
[14:31:15] ✓ Paper 2/25: Neural Networks Explained
...
[14:35:20] ✓ Paper 25/25: AI Safety Considerations
[14:35:21] 📝 Generating comprehensive report...
[14:35:30] ✓ Report generated
[14:35:31] 💾 Saving to ./reports/research_analysis_20250107.md
[14:35:32] ======================================================================
[14:35:32] ✅ STAGE 4: COMPLETION
[14:35:32]    ✓ Workflow finished (Exit code: 0)
[14:35:32]    ✓ Duration: 5m 32s
[14:35:32] ======================================================================
[14:35:32] 🎉 Workflow completed successfully!
```

---

## 🔐 Security Notes

1. **Local only** - UI expects backend on localhost
2. **No authentication** - Add auth for production
3. **File paths visible** - All paths are shown to user
4. **API calls visible** - Full transparency by design

---

## 🎯 Next Steps

### For Users
1. Start the backend
2. Start the frontend
3. Select a workflow
4. Watch the magic happen!

### For Developers
1. Add new workflows to `WORKFLOWS` array in `WorkflowSelector.js`
2. Ensure workflow Python scripts print clear logs
3. Use `input()` for human approvals
4. Test with frontend to ensure logs look good

---

**Happy Workflow Execution!** 🚀

For questions or issues, check:
- Backend terminal logs
- Browser console (F12)
- Network tab for API calls
- This guide!
