# CRMS - Quick Start Guide

## 5-Minute Setup

### Prerequisites Check
- [ ] Python 3.8+ installed
- [ ] MySQL Server running
- [ ] Git (optional)

### Step 1: Extract Project (1 minute)
```
Extract the Crime Record Management folder to your desired location
```

### Step 2: MySQL Setup (2 minutes)
```bash
# Start MySQL command line
mysql -u root -p

# In MySQL:
CREATE DATABASE CRMS;
USE CRMS;
SOURCE path/to/database/schema.sql;
```

### Step 3: Backend Setup (1 minute)
```bash
cd "Crime Record Management"

# Create virtual environment
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Step 4: Start the Application
```bash
# Terminal 1: Start Backend
python backend/app.py
# Opens on http://localhost:5000

# Terminal 2: Start Analytics (optional)
python analytics/analytics.py
```

### Step 5: Access Application
```
Open frontend/login.html in your web browser
```

---

## Default Test Credentials

```
Username: inspector01
Password: password123
Station: Central Police Station
```

---

## Project Directory Structure

```
Crime Record Management/
├── database/
│   ├── schema.sql          ← Run this first in MySQL
│   └── sample_data.sql     ← Sample test data
├── frontend/
│   ├── login.html
│   ├── dashboard.html
│   ├── styles.css
│   ├── login.js
│   └── dashboard.js
├── backend/
│   ├── app.py              ← Main application
│   ├── config.py
│   └── utils.py
├── analytics/
│   ├── analytics.py        ← Prediction engine
│   └── predictions.py
├── docs/
│   ├── README.md           ← Full documentation
│   └── DATABASE_DESIGN.md
├── requirements.txt        ← Python packages
└── setup.sh               ← Quick setup script
```

---

## Key Features Walkthrough

### 1. Login
- Secure JWT-based authentication
- Role-based access (Inspector, Officer, Admin)

### 2. Dashboard
- Quick statistics overview
- Recent FIRs list
- Multi-module navigation

### 3. FIR Management
- Create and file new FIRs
- Track status
- Link suspects and victims

### 4. Crime Analytics
- Crime distribution charts
- Geographic hotspot analysis
- Temporal trend visualization

### 5. AI Prediction
- Predict crime hotspots
- Forecast future trends
- Risk score calculation

---

## API Endpoints Quick Reference

```
Authentication:
POST   /api/auth/login

Dashboard:
GET    /api/dashboard/stats

FIRs:
GET    /api/fir/list
POST   /api/fir/create
DELETE /api/fir/delete/<id>

Suspects:
GET    /api/suspect/list
POST   /api/suspect/create

Victims:
GET    /api/victim/list
POST   /api/victim/create

Officers:
GET    /api/officer/list

Case Status:
GET    /api/case-status/list

Analytics:
POST   /api/prediction/run
```

---

## Troubleshooting

### "Cannot connect to database"
```bash
# Check MySQL is running:
mysql -u root -p
# If it fails, start MySQL service

# Verify database exists:
SHOW DATABASES;

# Check credentials in .env file
```

### "Module not found"
```bash
# Reinstall requirements:
pip install --upgrade pip
pip install -r requirements.txt --force-reinstall
```

### "Backend not responding"
```bash
# Check if backend is running:
# Should see: "Running on http://0.0.0.0:5000"

# Kill and restart:
Ctrl+C
python backend/app.py
```

### Page won't load
```bash
# Check browser console (F12) for errors
# Verify backend URL in frontend JavaScript
# Clear browser cache
```

---

## Common Tasks

### Add a New Police Officer
1. Go to "Officer Management"
2. Click "+ Add New Officer"
3. Fill details and save

### File New FIR
1. Go to "FIR Management"
2. Click "+ Add New FIR"
3. Select crime type, location, and details
4. Click Save

### View Crime Analytics
1. Go to "Crime Analytics"
2. Choose date range
3. View various charts and statistics

### Run Crime Prediction
1. Go to "AI Crime Prediction"
2. Click "Run Prediction Analysis"
3. View hotspot and trend predictions

---

## File Locations Reference

- Dashboard: `frontend/dashboard.html`
- Login: `frontend/login.html`
- Styles: `frontend/styles.css`
- Backend Server: `backend/app.py`
- Database Schema: `database/schema.sql`
- Analytics Engine: `analytics/analytics.py`
- Full Docs: `docs/README.md`

---

## Next Steps for Development

1. **Custom branding**: Update logo and colors in `frontend/styles.css`
2. **Real database**: Configure `.env` file with production database
3. **Email notifications**: Set mail configuration in `.env`
4. **Data export**: Add PDF/Excel export functionality
5. **Mobile app**: Use the REST API to build mobile version
6. **Backup automation**: Schedule automated database backups
7. **Performance tuning**: Run database optimization queries

---

## Support & Documentation

- **Full README**: See `docs/README.md`
- **Database Design**: See `docs/DATABASE_DESIGN.md`
- **API Documentation**: See `docs/API_DOCUMENTATION.md`
- **ER Diagram**: See `docs/ER_DIAGRAM.md`

---

## Important Security Notes

1. Change `JWT_SECRET_KEY` in production
2. Use HTTPS in production
3. Store passwords in environment variables
4. Update MySQL password
5. Enable SSL for database connections
6. Regularly backup database
7. Monitor access logs
8. Update dependencies regularly

---

## Team Information

**Project**: Crime Record Management System (CRMS)  
**Team**: Sharad Sharma, Adarsh Singh, Vinay Pratap Singh (Batch E4)  
**Submitted to**: Prof. Ankur Gupta  
**Academic Year**: 2025-2026

---

## Version History

- **v1.0.0** (April 5, 2026): Initial Release
  - Core FIR management
  - Suspect and victim tracking
  - Basic analytics
  - JWT authentication
  - Crime prediction engine

---

**Ready to start? Open `frontend/login.html` in your browser!**
