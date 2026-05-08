@echo off
echo Starting Crime Record Management System...

REM Start the backend API server in a new window
start "CRMS Backend Server" cmd /k "echo Starting Flask Server... && python backend\app.py"

REM Start the frontend HTTP server in a new window
start "CRMS Frontend Server" cmd /k "echo Starting Web Server... && python -m http.server 8000"

echo Both servers are starting up!
echo Default credentials for login:
echo Username: inspector01
echo Password: password123

echo Waiting a few seconds for the servers to initialize...
timeout /t 3 /nobreak > nul

echo Launching application in your default web browser...
start http://localhost:8000/frontend/login.html
