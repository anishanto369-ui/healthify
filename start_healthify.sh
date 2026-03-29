#!/bin/bash
cd ~/HEALTHIFY-Enterprise
echo "🚀 STARTING HEALTHIFY SOVEREIGN ENTERPRISE STACK..."

# 1. Activate the environment and start Backend
source venv/bin/activate
uvicorn backend.api.main:app --port 8000 &
BACKEND_PID=$!

# 2. Start the Frontend Server
python3 -m http.server 3000 --directory frontend &
FRONTEND_PID=$!

# 3. Start the Data Janitor
python3 backend/core/hot_loader.py &
JANITOR_PID=$!

echo "✅ ALL SYSTEMS ONLINE"
echo "🖥️  Frontend: http://localhost:3000"
echo "🧠 Backend: http://localhost:8000"
echo "---------------------------------------"
echo "Press Ctrl+C to shut down all services."

trap "kill $BACKEND_PID $FRONTEND_PID $JANITOR_PID; echo '🛑 Shutdown complete.'; exit" INT
wait
