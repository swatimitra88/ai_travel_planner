#!/bin/bash
# Start Atlas backend and frontend together
# Usage: ./start.sh

set -e

echo ""
echo "✈️  Starting Atlas — AI Travel Planner"
echo "======================================="
echo ""

if [ ! -d "backend" ] || [ ! -d "frontend" ]; then
  echo "❌ Run this script from the project root (the folder containing backend/ and frontend/)"
  exit 1
fi

# Start backend
echo "🔷 Starting FastAPI backend on port 8000..."
cd backend
if [ ! -d ".venv" ]; then
  echo "   → Creating virtual environment..."
  python3 -m venv .venv
  echo "   → Installing dependencies..."
  .venv/bin/pip install -q -r requirements.txt
fi
.venv/bin/uvicorn app.main:app --reload --host 0.0.0.0 --port 8000 &
BACKEND_PID=$!
cd ..

echo "   → Waiting for backend..."
sleep 3

# Start frontend
echo ""
echo "🔶 Starting React frontend on port 5173..."
cd frontend
if [ ! -d "node_modules" ]; then
  echo "   → Installing npm packages..."
  npm install --silent
fi
npm run dev &
FRONTEND_PID=$!
cd ..

echo ""
echo "✅ Atlas is running!"
echo ""
echo "   Backend:  http://localhost:8000"
echo "   Frontend: http://localhost:5173"
echo "   API Docs: http://localhost:8000/docs"
echo ""
echo "Press Ctrl+C to stop both servers."

trap "echo ''; echo 'Stopping...'; kill $BACKEND_PID $FRONTEND_PID 2>/dev/null; exit 0" SIGINT SIGTERM
wait
