#!/bin/bash

echo "========================================"
echo "  LINKER WORKFLOWS UI"
echo "  Starting Frontend..."
echo "========================================"
echo ""

# Check if node_modules exists
if [ ! -d "node_modules" ]; then
    echo "[INFO] Installing dependencies..."
    npm install
    echo ""
fi

echo "[INFO] Starting development server..."
echo "[INFO] UI will open at http://localhost:3000"
echo ""
echo "[IMPORTANT] Make sure backend is running on port 8001"
echo "            Run: python backend/workflow_api.py"
echo ""

npm start
