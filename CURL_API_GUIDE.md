# 📋 How to Use Workflow API with curl (Windows PowerShell)

## 🚀 Quick Guide

### **1. List Available Workflows**
```powershell
Invoke-WebRequest -Uri "http://localhost:8001/api/workflows" -UseBasicParsing | Select-Object -ExpandProperty Content
```

### **2. Start a Workflow**
```powershell
$body = '{"workflow_id": "financial_analyzer", "parameters": {}}'
Invoke-WebRequest -Uri "http://localhost:8001/api/workflows/run" -Method POST -Body $body -ContentType "application/json" -UseBasicParsing | Select-Object -ExpandProperty Content
```

**Response**:
```json
{"run_id":"2f25b865-8ad8-4cc4-9049-8d2ba4834b8f","status":"started"}
```

### **3. Check Workflow Status (Replace with actual run_id)**
```powershell
Invoke-WebRequest -Uri "http://localhost:8001/api/workflows/status/2f25b865-8ad8-4cc4-9049-8d2ba4834b8f" -UseBasicParsing | Select-Object -ExpandProperty Content
```

### **4. List All Workflow Runs**
```powershell
Invoke-WebRequest -Uri "http://localhost:8001/api/workflows/runs" -UseBasicParsing | Select-Object -ExpandProperty Content
```

---

## 🔧 Common Workflow IDs

| Workflow ID | Name | Description |
|-------------|------|-------------|
| `research_assistant` | Research Assistant | AI-powered research with knowledge base |
| `financial_analyzer` | Financial Analyzer | Analyze financial documents |
| `pitch_deck_analyzer` | Pitch Deck Analyzer | Review startup pitch decks |
| `hr_resume_screener` | HR Resume Screener | Screen and rank resumes |
| `podcast_creator` | Podcast Creator | Generate podcast scripts |
| `sector_analyzer` | Sector Analyzer | Deep dive sector analysis |
| `prd_automation` | PRD Automation | Generate Product Requirement Documents |

---

## 📊 Example: Complete Workflow Execution

### **Step 1: Start Financial Analyzer**
```powershell
$body = '{"workflow_id": "financial_analyzer", "parameters": {}}'
$response = Invoke-WebRequest -Uri "http://localhost:8001/api/workflows/run" -Method POST -Body $body -ContentType "application/json" -UseBasicParsing | Select-Object -ExpandProperty Content
$run_id = ($response | ConvertFrom-Json).run_id
Write-Host "Started workflow with Run ID: $run_id"
```

### **Step 2: Monitor Progress**
```powershell
# Check status every 2 seconds
for ($i=0; $i -lt 30; $i++) {
    $status = Invoke-WebRequest -Uri "http://localhost:8001/api/workflows/status/$run_id" -UseBasicParsing | Select-Object -ExpandProperty Content
    $status_obj = $status | ConvertFrom-Json
    Write-Host "Status: $($status_obj.status) - $($status_obj.progress)%"
    if ($status_obj.status -eq "completed") {
        Write-Host "Workflow completed!"
        break
    }
    Start-Sleep -Seconds 2
}
```

### **Step 3: Get Final Results**
```powershell
Invoke-WebRequest -Uri "http://localhost:8001/api/workflows/status/$run_id" -UseBasicParsing | Select-Object -ExpandProperty Content
```

---

## 🎯 Real Example Output

**Status Response**:
```json
{
  "run_id": "2f25b865-8ad8-4cc4-9049-8d2ba4834b8f",
  "workflow_id": "financial_analyzer",
  "status": "completed",
  "progress": 100,
  "result": {
    "output": "Workflow completed successfully",
    "output_file": "Report saved: financial_analysis_Financial_Company_20251106_183047.md",
    "full_log": "🔧 Initializing Financial Knowledge Base with Voyage AI embeddings...\n\n======================================================================\n📊 Financial Analysis System - Asset Management & Financial Services\n======================================================================\n\n🔧 Powered by LlamaIndex (parsing) + Voyage AI (embeddings)\n----------------------------------------------------------------------\n\n📚 Loading 4 financial documents...\n------------------------------------------------------------\n📄 Parsing: CREDITACC IP Q2FY26.pdf\n   ✅ Extracted 44 chunks\n✅ Added 44 chunks from CREDITACC IP Q2FY26.pdf\n📄 Parsing: M&MFIN IP Q1FY26.pdf\n   ✅ Extracted 54 chunks\n✅ Added 54 chunks from M&MFIN IP Q1FY26.pdf\n📄 Parsing: POONAWALLA IP Q2FY26.pdf\n   ✅ Extracted 39 chunks\n✅ Added 39 chunks from POONAWALLA IP Q2FY26.pdf\n📄 Parsing: SHRIRAMFIN IP Q2FY26.pdf\n   ✅ Extracted 77 chunks\n✅ Added 77 chunks from SHRIRAMFIN IP Q2FY26.pdf\n\n✅ Loaded documents for analysis\n\n----------------------------------------------------------------------\nAuto mode: Analyzing Financial Company\n\n----------------------------------------------------------------------\nAuto mode: Running all analyses (Comprehensive Report)\n\n======================================================================\n🚀 Analyzing: Financial Company\n======================================================================\n\n🎯 Running Sector Metrics Analysis...\n\n📈 Running Growth & Profitability Analysis...\n\n🔍 Running General Financial Analysis...\n\n📊 Synthesizing Comprehensive Report...\n\n======================================================================\n💾 Saving Analysis Report\n======================================================================\n✅ Report saved: financial_analysis_Financial_Company_20251106_183047.md\n\n======================================================================\n🎉 Analysis Complete!\n======================================================================\n📊 Company: Financial Company\n📄 Report: financial_analysis_Financial_Company_20251106_183047.md\n🔍 Workflows executed: 4\n======================================================================\n",
    "summary": "\n======================================================================\n🎉 Analysis Complete!\n======================================================================\n📊 Company: Financial Company\n📄 Report: financial_analysis_Financial_Company_20251106_183047.md\n🔍 Workflows executed: 4\n======================================================================\n"
  },
  "error": null,
  "started_at": "2025-11-06T18:28:07.218477",
  "completed_at": "2025-11-06T18:30:48.634770",
  "execution_log": [
    "🔧 Initializing Financial Knowledge Base with Voyage AI embeddings...",
    "======================================================================",
    "📊 Financial Analysis System - Asset Management & Financial Services",
    "======================================================================",
    "🔧 Powered by LlamaIndex (parsing) + Voyage AI (embeddings)",
    "----------------------------------------------------------------------",
    "📚 Loading 4 financial documents...",
    "------------------------------------------------------------",
    "📄 Parsing: CREDITACC IP Q2FY26.pdf",
    "✅ Extracted 44 chunks",
    "✅ Added 44 chunks from CREDITACC IP Q2FY26.pdf",
    "📄 Parsing: M&MFIN IP Q1FY26.pdf",
    "✅ Extracted 54 chunks",
    "✅ Added 54 chunks from M&MFIN IP Q1FY26.pdf",
    "📄 Parsing: POONAWALLA IP Q2FY26.pdf",
    "✅ Extracted 39 chunks",
    "✅ Added 39 chunks from POONAWALLA IP Q2FY26.pdf",
    "📄 Parsing: SHRIRAMFIN IP Q2FY26.pdf",
    "✅ Extracted 77 chunks",
    "✅ Added 77 chunks from SHRIRAMFIN IP Q2FY26.pdf",
    "✅ Loaded documents for analysis",
    "----------------------------------------------------------------------",
    "Auto mode: Analyzing Financial Company",
    "----------------------------------------------------------------------",
    "Auto mode: Running all analyses (Comprehensive Report)",
    "======================================================================",
    "🚀 Analyzing: Financial Company",
    "======================================================================",
    "🎯 Running Sector Metrics Analysis...",
    "📈 Running Growth & Profitability Analysis...",
    "🔍 Running General Financial Analysis...",
    "📊 Synthesizing Comprehensive Report...",
    "======================================================================",
    "💾 Saving Analysis Report",
    "======================================================================",
    "✅ Report saved: financial_analysis_Financial_Company_20251106_183047.md",
    "======================================================================",
    "🎉 Analysis Complete!",
    "======================================================================",
    "📊 Company: Financial Company",
    "📄 Report: financial_analysis_Financial_Company_20251106_183047.md",
    "🔍 Workflows executed: 4",
    "======================================================================"
  ],
  "current_step": "======================================================================"
}
```

---

## 💡 Tips

### **1. Parse JSON Response**
```powershell
$response = Invoke-WebRequest -Uri "http://localhost:8001/api/workflows/status/2f25b865-8ad8-4cc4-9049-8d2ba4834b8f" -UseBasicParsing | Select-Object -ExpandProperty Content
$data = $response | ConvertFrom-Json
Write-Host "Status: $($data.status)"
Write-Host "Progress: $($data.progress)%"
Write-Host "Current Step: $($data.current_step)"
```

### **2. Get Execution Log**
```powershell
$data = $response | ConvertFrom-Json
$data.execution_log | ForEach-Object { Write-Host $_ }
```

### **3. Check for Errors**
```powershell
if ($data.error) {
    Write-Host "Error: $($data.error)" -ForegroundColor Red
} else {
    Write-Host "Success!" -ForegroundColor Green
}
```

---

## 🔍 Troubleshooting

### **Common Issues**:

1. **"Workflow not found"** - Check if workflow_id is correct
2. **"Run ID not found"** - Use a valid run_id from the run response
3. **Connection refused** - Make sure backend is running on port 8001

### **Check Backend Status**:
```powershell
Invoke-WebRequest -Uri "http://localhost:8001/health" -UseBasicParsing | Select-Object -ExpandProperty Content
```

---

## ✅ Summary

**Key Points**:
1. ✅ Replace `{run_id}` with actual run ID from the run response
2. ✅ Use `Invoke-WebRequest` for Windows PowerShell
3. ✅ Parse JSON with `ConvertFrom-Json`
4. ✅ Monitor progress by checking status repeatedly
5. ✅ Check `execution_log` for all workflow steps

**Your workflow API is fully functional!** 🚀
