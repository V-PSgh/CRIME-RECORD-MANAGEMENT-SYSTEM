#!/bin/bash
# Crime Record Management System - Setup Script

echo "========================================="
echo "CRMS - Project Setup"
echo "========================================="
echo ""

# Create Python virtual environment
echo "Creating Python virtual environment..."
python -m venv venv

# Activate virtual environment
source venv/Scripts/activate 2>/dev/null || . venv/bin/activate

# Install dependencies
echo "Installing Python dependencies..."
pip install -r requirements.txt

# Database setup
echo ""
echo "========================================="
echo "Database Setup"
echo "========================================="
echo "Please ensure MySQL is running on your system."
echo "Run the following in MySQL:"
echo ""
echo "1. Create database: CREATE DATABASE CRMS;"
echo "2. Import schema: SOURCE database/schema.sql;"
echo ""

echo "========================================="
echo "Setup Complete!"
echo "========================================="
echo ""
echo "To start the backend server:"
echo "  python backend/app.py"
echo ""
echo "To run analytics:"
echo "  python analytics/analytics.py"
echo ""
echo "To open the frontend:"
echo "  Open frontend/login.html in your web browser"
echo ""
