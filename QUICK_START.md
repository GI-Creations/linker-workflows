# 🚀 QUICK START - Linker Workflows UI

## One-Command Start (Recommended)

### Windows:
```bash
START_UI.bat
```

### Linux/Mac:
```bash
./START_UI.sh
```

**That's it!** Both backend and frontend will start automatically.

---

## Manual Start

### Step 1: Start Backend
```bash
cd backend
python workflow_api.py
```
✅ Backend running at: **http://localhost:8001**

### Step 2: Start Frontend
```bash
cd frontend
npm start
```
✅ UI opens at: **http://localhost:3000**

---

## First Time Setup

If this is your first time:

```bash
cd frontend
npm install
```

Wait 1-2 minutes for dependencies to install.

---

## What You'll See

1. **Home Screen** - Grid of 7 workflows
2. **Click any workflow** - Opens terminal view
3. **Click "Start Execution"** - Workflow begins
4. **Watch real-time logs** - Every step visible
5. **Respond to prompts** - When approval needed
6. **View results** - Output files and summary

---

## Available Workflows

| Workflow | What It Does |
|----------|--------------|
| 🔬 Research Assistant | AI research with papers |
| 💰 Financial Analyzer | Analyze company financials |
| 📊 Pitch Deck Analyzer | Review startup decks |
| 📋 HR Resume Screener | Screen resumes |
| 🎙️ Podcast Creator | Generate podcasts |
| 📈 Sector Analyzer | Compare companies |
| 📝 PRD Automation | Create product docs |

---

## Key Features

✅ **Real-time logs** - See everything as it happens
✅ **Human approval** - Workflows pause for your input
✅ **Full transparency** - Every operation visible
✅ **Progress tracking** - Visual progress bars
✅ **Knowledge bases** - Manage document collections

---

## Troubleshooting

### Can't start?
- Make sure you're in the correct directory
- Check Python is installed: `python --version`
- Check Node.js is installed: `node --version`

### Backend won't start?
```bash
cd backend
pip install -r requirements.txt
python workflow_api.py
```

### Frontend won't start?
```bash
cd frontend
npm install
npm start
```

### Still having issues?
Check these files:
- **UI_GUIDE.md** - Complete guide
- **NEW_UI_COMPLETE.md** - Implementation details
- **frontend/README.md** - Frontend docs

---

## URLs

- **Frontend UI:** http://localhost:3000
- **Backend API:** http://localhost:8001
- **API Docs:** http://localhost:8001/docs

---

## Documentation

- 📘 **UI_GUIDE.md** - Complete user guide (6500+ words)
- 📗 **NEW_UI_COMPLETE.md** - Implementation overview
- 📕 **frontend/README.md** - Frontend documentation
- 📙 **QUICK_START.md** - This file

---

## Need Help?

1. Check browser console (F12)
2. Check backend terminal output
3. Read UI_GUIDE.md
4. Verify both services are running

---

**That's all you need to know!** 🎉

Just run `START_UI.bat` and select a workflow.

**The UI will guide you through the rest.**
