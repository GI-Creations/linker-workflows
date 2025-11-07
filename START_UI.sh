#!/bin/bash

echo "========================================"
echo "  LINKER WORKFLOWS"
echo "  Complete System Startup"
echo "========================================"
echo ""

echo "[1/2] Starting Backend API..."
echo ""
cd backend
python workflow_api.py &
BACKEND_PID=$!
cd ..

sleep 3

echo ""
echo "[2/2] Starting Frontend UI..."
echo ""
cd frontend
npm start &
FRONTEND_PID=$!
cd ..

echo ""
echo "========================================"
echo "  SYSTEM STARTED"
echo "========================================"
echo ""
echo "Backend API: http://localhost:8001 (PID: $BACKEND_PID)"
echo "Frontend UI: http://localhost:3000 (PID: $FRONTEND_PID)"
echo ""
echo "Press Ctrl+C to stop both services"
echo ""

# Wait for Ctrl+C
trap "kill $BACKEND_PID $FRONTEND_PID; exit" INT
wait
