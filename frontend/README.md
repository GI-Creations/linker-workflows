# Linker Workflows UI

A transparent, terminal-style UI for executing AI workflows with full visibility into every process.

## Features

✅ **Real-time Execution Logs** - See every step as it happens, just like in the terminal
✅ **Human-in-the-Loop** - Workflows pause for your approval when needed
✅ **Full Transparency** - Every API call, file operation, and decision is visible
✅ **Knowledge Base Integration** - Manage and connect your knowledge bases
✅ **Progress Tracking** - Visual progress bars and status indicators
✅ **Terminal-style Interface** - Familiar console-like experience

## Quick Start

### 1. Install Dependencies

```bash
npm install
```

### 2. Start the UI

```bash
npm start
```

The UI will open at: **http://localhost:3000**

### 3. Ensure Backend is Running

The backend API must be running on port 8001:

```bash
cd ..
python backend/workflow_api.py
```

## Available Workflows

1. **Research Assistant** 🔬 - AI-powered research with knowledge base integration
2. **Financial Analyzer** 💰 - Analyze financial documents and generate insights
3. **Pitch Deck Analyzer** 📊 - Review startup pitch decks with detailed feedback
4. **HR Resume Screener** 📋 - Screen and rank resumes based on requirements
5. **Podcast Creator** 🎙️ - Generate engaging podcast scripts and audio
6. **Sector Analyzer** 📈 - Deep dive sector analysis comparing companies
7. **PRD Automation** 📝 - Generate Product Requirement Documents

## How It Works

### Step 1: Select a Workflow
Choose from the available workflows on the home screen.

### Step 2: Execute
Click "Start Execution" to begin. You'll see:
- Real-time logs as they're generated
- Progress bars showing completion percentage
- Timestamps for each log entry
- Color-coded messages (success, error, warning, info)

### Step 3: Human Approval (if needed)
When a workflow needs your input:
- Execution pauses automatically
- You'll see a highlighted prompt
- Provide your response
- Workflow continues after your approval

### Step 4: Review Results
Once complete, you'll see:
- Summary of what was accomplished
- Output file locations
- Total execution time
- Option to run again

## Knowledge Base Management

Click "Knowledge Bases" to:
- View existing knowledge bases
- Create new knowledge bases
- Manage document collections
- See file counts and paths

Knowledge bases are used by workflows to provide context-aware results.

## Terminal Display

The terminal shows different types of logs:

- **🔵 BLUE (Header)** - Stage names and important sections
- **🟢 GREEN (Success)** - Successful operations and completions
- **🔴 RED (Error)** - Errors and failures
- **🟡 YELLOW (Warning)** - Warnings and user input requests
- **⚪ WHITE (Log)** - Standard output and information
- **⚫ GRAY (System)** - System messages and timestamps

## Configuration

Create a `.env` file in the frontend directory to customize:

```env
REACT_APP_API_URL=http://localhost:8001
```

## Folder Structure

```
frontend/
├── public/
│   └── index.html          # HTML template
├── src/
│   ├── components/
│   │   ├── WorkflowSelector.js    # Workflow selection screen
│   │   ├── WorkflowSelector.css
│   │   ├── Terminal.js            # Terminal execution display
│   │   ├── Terminal.css
│   │   ├── KnowledgeBaseManager.js # Knowledge base management
│   │   └── KnowledgeBaseManager.css
│   ├── App.js              # Main application component
│   ├── App.css             # Main styles
│   ├── index.js            # Entry point
│   └── index.css           # Global styles
├── package.json            # Dependencies
└── README.md              # This file
```

## Troubleshooting

### UI doesn't connect to backend
- Ensure backend is running: `python backend/workflow_api.py`
- Check backend is on port 8001
- Verify CORS is enabled in backend

### Logs not updating
- Check browser console for errors
- Verify workflow is running on backend
- Refresh the page and try again

### Human input not working
- Ensure you're clicking "Submit" or pressing Enter
- Check backend terminal for input receipt
- Verify the workflow supports human input

## Build for Production

```bash
npm run build
```

Creates optimized production build in `build/` folder.

## Support

For issues or questions:
1. Check backend logs
2. Check browser console
3. Verify all dependencies are installed
4. Ensure backend API is running

---

**Made with transparency in mind** 💡
