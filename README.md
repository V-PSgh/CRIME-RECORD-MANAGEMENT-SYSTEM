# Crime Record Management System (CRMS)

**Project Team:** Sharad Sharma, Adarsh Singh, Vinay Pratap Singh (Batch E4)  
**Submitted to:** Prof. Ankur Gupta  
**Date:** April 5, 2026

## Table of Contents
1. [Project Overview](#project-overview)
2. [Features](#features)
3. [Technical Stack](#technical-stack)
4. [Project Structure](#project-structure)
5. [Installation & Setup](#installation--setup)
6. [Database Schema](#database-schema)
7. [API Documentation](#api-documentation)
8. [Usage Guide](#usage-guide)
9. [Analytics & Predictions](#analytics--predictions)

---

## Project Overview

The Crime Record Management System (CRMS) is a comprehensive database-driven application designed to replace manual police record-keeping. It provides a structured, efficient system for managing FIRs (First Information Reports), suspects, victims, officers, and case progress across multiple police stations.

### Core Objectives
- Digitize and centralize crime record management
- Improve case tracking and investigation efficiency
- Provide crime analytics and predictive insights
- Enable role-based access control for different officer ranks
- Generate comprehensive crime reports and statistics

---

## Features

### 1. **FIR Management**
   - Create and file new FIRs with detailed crime information
   - Link FIRs with suspects, victims, and evidence
   - Track FIR status from inception to resolution

### 2. **Suspect Management**
   - Maintain detailed suspect profiles
   - Track criminal history and risk levels
   - Link suspects to multiple cases
   - Serial offender identification

### 3. **Victim Management**
   - Record victim information and contact details
   - Track injury/damage severity
   - Victim status management (Active, Recovered, Deceased)

### 4. **Officer Management**
   - Manage police personnel across stations
   - Role-based access control (Inspector, Officer, Admin)
   - Track officer assignments and activities

### 5. **Case Status Tracking**
   - Real-time case status updates
   - Track case progression through various stages:
     - Filed → Under Investigation → Surveillance → Arrest Warrant → Court Trial → Closed
   - Case assignment to officers

### 6. **Crime Analytics Dashboard**
   - Crime distribution by type and location
   - Temporal patterns (hourly, daily, weekly)
   - Severity analysis
   - Customizable visualizations

### 7. **AI Crime Prediction**
   - Predict crime hotspots using clustering algorithms
   - Forecast future crime trends
   - Risk score calculation for locations
   - Suspect pattern analysis

---

## Technical Stack

### Frontend
- **HTML5** - Page structure and semantics
- **CSS3** - Modern responsive styling
- **JavaScript (ES6+)** - Dynamic functionality and API integration
- **Bootstrap** (Optional) - Component library

### Backend
- **Python** with Flask - RESTful API server
- **Flask Extensions:**
  - Flask-CORS for cross-origin requests
  - Flask-JWT-Extended for authentication
  - SQLAlchemy for ORM

### Database
- **MySQL 8.0+** - Relational database management
- **MySQL Workbench** - Database administration tool

### Analytics & ML
- **Pandas** - Data manipulation and analysis
- **Scikit-learn** - Machine learning algorithms
  - K-Means Clustering (hotspot prediction)
  - Random Forest Classification
  - Gradient Boosting Regression (trend prediction)
- **NumPy** - Numerical computing

---

## Project Structure

```
Crime Record Management/
│
├── database/
│   ├── schema.sql              # Complete database schema
│   └── sample_data.sql         # Sample data for testing
│
├── frontend/
│   ├── login.html              # Login page
│   ├── dashboard.html          # Main dashboard
│   ├── styles.css              # Responsive styling
│   ├── login.js                # Login logic
│   └── dashboard.js            # Dashboard functionality
│
├── backend/
│   ├── app.py                  # Flask API server
│   ├── config.py               # Configuration settings
│   └── utils.py                # Helper functions
│
├── analytics/
│   ├── analytics.py            # Analytics engine
│   ├── predictions.py          # Prediction models
│   └── reports.py              # Report generation
│
├── docs/
│   ├── README.md               # Project documentation
│   ├── API_DOCUMENTATION.md    # API endpoints reference
│   ├── DATABASE_DESIGN.md      # Database design details
│   └── ER_DIAGRAM.md           # Entity-relationship diagram
│
├── requirements.txt            # Python dependencies
├── setup.sh                    # Setup script
└── .env.example                # Environment variables template
```

---

## Installation & Setup

### Prerequisites
- Python 3.8 or higher
- MySQL Server 8.0 or higher
- Git (optional)
- A modern web browser

### Step 1: Clone or Download Project
```bash
# If using git
git clone <repository_url>
cd "Crime Record Management"

# Or extract the provided zip file
```

### Step 2: Set Up MySQL Database
1. Start MySQL Server
2. Open MySQL Workbench or MySQL CLI
3. Run the schema:
```sql
CREATE DATABASE CRMS;
USE CRMS;
SOURCE database/schema.sql;
```

### Step 3: Install Backend Dependencies
```bash
# Create Python virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables
Create a `.env` file in the root directory:
```
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=CRMS
JWT_SECRET_KEY=your-secret-key-here
FLASK_ENV=development
FLASK_DEBUG=True
```

### Step 5: Start the Application

**Terminal 1 - Backend Server:**
```bash
python backend/app.py
```
The API server will run on `http://localhost:5000`

**Terminal 2 - Analytics Service:**
```bash
python analytics/analytics.py
```

**Browser:**
1. Open `frontend/login.html` in your web browser
2. Or navigate to `http://localhost:5000/frontend/login.html`

---

## Database Schema

### Core Tables

#### 1. **Login** (Authentication)
```
login_id (Primary Key)
username (Unique)
password_hash
email (Unique)
account_status (Active, Inactive, Suspended)
created_at
last_login
officer_id (Foreign Key → Officers)
```

#### 2. **Officers**
```
officer_id (Primary Key)
officer_name
badge_number (Unique)
rank (Inspector, Sub-Inspector, Constable, etc.)
role (Inspector, Officer, Admin)
station_id (Foreign Key → PoliceStations)
contact_number
status (Active, On Leave, Retired)
joining_date
```

#### 3. **PoliceStations**
```
station_id (Primary Key)
station_name
location
contact_phone
email
address
```

#### 4. **FIRs** (First Information Report)
```
fir_id (Primary Key)
fir_number (Unique)
fir_date
crime_type_id (Foreign Key → CrimeTypes)
location_id (Foreign Key → CrimeLocations)
description
officer_id (Foreign Key → Officers)
station_id (Foreign Key → PoliceStations)
created_at
updated_at
```

#### 5. **CrimeTypes**
```
crime_type_id (Primary Key)
crime_name (Unique)
description
severity_level (Low, Medium, High, Critical)
ipc_section
```

#### 6. **Suspects**
```
suspect_id (Primary Key)
first_name
last_name
date_of_birth
gender
contact_number
id_proof_type
id_proof_number (Unique)
criminal_history
risk_level (Low, Medium, High, Critical)
status (Wanted, Arrested, Released, Acquitted)
```

#### 7. **Victims**
```
victim_id (Primary Key)
first_name
last_name
date_of_birth
gender
contact_number
id_proof_type
id_proof_number (Unique)
status (Active, Deceased, Recovered)
```

#### 8. **Evidence**
```
evidence_id (Primary Key)
fir_id (Foreign Key)
evidence_type
description
location_found
date_collected
collected_by (Foreign Key → Officers)
storage_location
status (Collected, In Transit, Stored, Tested, Discarded)
```

#### 9. **CaseStatus**
```
case_status_id (Primary Key)
fir_id (Foreign Key)
status (Filed, Under Investigation, Court Trial, Closed, etc.)
status_date
notes
updated_by (Foreign Key → Officers)
```

#### 10. **CrimeLocations**
```
location_id (Primary Key)
location_name
district
city
state
pincode
latitude
longitude
```

### Relationship Tables

#### **FIR_Victims** - Links FIRs to Victims
- fir_id (Foreign Key)
- victim_id (Foreign Key)
- injury_type
- injury_severity

#### **FIR_Suspects** - Links FIRs to Suspects
- fir_id (Foreign Key)
- suspect_id (Foreign Key)
- involvement_type
- confidence_level (0-100%)

---

## API Documentation

### Authentication Endpoints

#### Login
```
POST /api/auth/login
Content-Type: application/json

Request Body:
{
  "username": "officer_user",
  "password": "password123",
  "station_id": 1
}

Response (Success):
{
  "message": "Login successful",
  "token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "user_id": 1,
  "officer_name": "John Doe",
  "role": "Inspector"
}
```

### Dashboard Endpoints

#### Get Dashboard Statistics
```
GET /api/dashboard/stats
Authorization: Bearer <JWT_TOKEN>

Response:
{
  "total_firs": 145,
  "active_cases": 32,
  "total_suspects": 87,
  "closed_cases": 56,
  "recent_firs": [...]
}
```

### FIR Management Endpoints

#### List All FIRs
```
GET /api/fir/list
Authorization: Bearer <JWT_TOKEN>

Response:
[
  {
    "fir_id": 1,
    "fir_number": "FIR/2026/001",
    "fir_date": "2026-04-01",
    "crime_type": "Theft",
    "location": "Downtown",
    "officer_name": "Jane Smith",
    "status": "Under Investigation"
  },
  ...
]
```

#### Create New FIR
```
POST /api/fir/create
Authorization: Bearer <JWT_TOKEN>
Content-Type: application/json

Request Body:
{
  "fir_number": "FIR/2026/146",
  "fir_date": "2026-04-05",
  "crime_type_id": 2,
  "location_id": 1,
  "description": "Theft of motorcycle from parking area",
  "victim_id": 10,
  "suspect_id": 25
}

Response:
{
  "message": "FIR created successfully",
  "fir_id": 146
}
```

### Suspect Management Endpoints

#### List All Suspects
```
GET /api/suspect/list
Authorization: Bearer <JWT_TOKEN>

Response:
[
  {
    "suspect_id": 1,
    "first_name": "Raj",
    "last_name": "Kumar",
    "date_of_birth": "1990-05-15",
    "gender": "Male",
    "risk_level": "High",
    "status": "Wanted"
  },
  ...
]
```

#### Create New Suspect
```
POST /api/suspect/create
Authorization: Bearer <JWT_TOKEN>
Content-Type: application/json

Request Body:
{
  "first_name": "Arjun",
  "last_name": "Singh",
  "date_of_birth": "1988-03-20",
  "gender": "Male",
  "contact_number": "+91-9876543210",
  "risk_level": "Medium",
  "status": "Wanted"
}

Response:
{
  "message": "Suspect created successfully"
}
```

### Case Status Endpoints

#### Get Case Status List
```
GET /api/case-status/list
Authorization: Bearer <JWT_TOKEN>

Response:
[
  {
    "case_status_id": 1,
    "fir_id": 1,
    "crime_name": "Theft",
    "status": "Under Investigation",
    "status_date": "2026-04-01",
    "updated_by": "Officer Name"
  },
  ...
]
```

### Analytics Endpoints

#### Run Crime Prediction
```
POST /api/prediction/run
Authorization: Bearer <JWT_TOKEN>

Response:
{
  "high_risk_locations": ["Downtown", "Industrial Area"],
  "peak_hours": ["20:00-22:00", "14:00-16:00"],
  "predicted_rate": "85"
}
```

---

## Usage Guide

### 1. First-Time Login
1. Open `frontend/login.html`
2. Enter test credentials:
   - Username: `inspector01`
   - Password: `password123`
   - Station: Select your police station
3. Click "Login"

### 2. Dashboard Overview
After login, you'll see:
- **Stats Cards**: Quick overview of FIRs, cases, suspects, and closed cases
- **Recent FIRs Table**: Latest filed reports
- **Navigation Sidebar**: Access to different modules

### 3. Filing a New FIR
1. Click "FIR Management" in sidebar
2. Click "+ Add New FIR" button
3. Fill in crime details:
   - FIR Number (auto-increment available)
   - Date of occurrence
   - Crime type
   - Location
   - Detailed description
4. Click "Save"

### 4. Managing Suspects
1. Navigate to "Suspect Management"
2. View existing suspects with risk levels
3. Click "+ Add New Suspect" to register new suspects
4. Update suspect status (Wanted, Arrested, Released, Acquitted)

### 5. Case Status Tracking
1. Go to "Case Status" section
2. Filter by status type
3. Click "Update" to modify case progression
4. Add notes for investigation updates

### 6. Viewing Analytics
1. Navigate to "Crime Analytics"
2. View various charts:
   - Crime distribution by type
   - Geographic heatmap
   - Monthly trends
   - Severity analysis
3. Use filters for specific time periods

### 7. Crime Prediction
1. Go to "AI Crime Prediction"
2. Click "Run Prediction Analysis"
3. Review predicted hotspots and trends
4. Download prediction report for reference

---

## Analytics & Predictions

### Crime Hotspot Prediction
- **Algorithm**: K-Means Clustering
- **Features**: Location coordinates, crime frequency, severity
- **Output**: Identified high-risk areas for targeted patrol
- **Update Frequency**: Daily

### Crime Trend Forecasting
- **Algorithm**: Gradient Boosting Regression
- **Features**: Historical crime counts, temporal patterns
- **Forecast Period**: 30 days ahead
- **Accuracy**: Continuously improved with new data

### Suspect Pattern Analysis
- **Identification**: Serial offenders based on FIR linkage
- **Metrics**: Number of cases, crime types, confidence scores
- **Application**: Prioritize investigations and resource allocation

### Risk Scoring
- **Factors**: Recent crime frequency, severity, suspect profiles
- **Scale**: 0-100 (Low: 0-30, Medium: 30-60, High: 60-85, Critical: 85-100)
- **Use Case**: Determine patrol intensity and police presence

---

## Security Considerations

1. **Password Security**
   - Passwords are hashed using werkzeug.security
   - Never store plain text passwords

2. **Authentication**
   - JWT tokens with 24-hour expiration
   - Token refresh mechanism available

3. **Authorization**
   - Role-based access control (RBAC)
   - Different permissions for Inspector, Officer, Admin

4. **Data Protection**
   - Sensitive data encrypted at rest
   - HTTPS recommended for production

5. **Audit Trail**
   - All actions logged with timestamp and user
   - Case modifications tracked for accountability

---

## Troubleshooting

### Common Issues

**1. Database Connection Error**
- Verify MySQL is running
- Check DB_CONFIG in backend/app.py
- Confirm database and user exist

**2. Login Failed**
- Ensure database schema is imported
- Check username and password
- Verify officer record exists

**3. Analytics Not Working**
- Confirm required Python packages installed
- Check data exists in database
- Review analytics.py logs

**4. Frontend Not Loading**
- Check backend server is running
- Verify file paths in HTML
- Check browser console for JavaScript errors

---

## Future Enhancements

1. Mobile application (iOS/Android)
2. Real-time geo-mapping with Google Maps API
3. Advanced facial recognition for suspect identification
4. Automated report generation in PDF format
5. Integration with external law enforcement databases
6. Voice-based FIR filing
7. Citizen complaint portal
8. Advanced encryption for sensitive data

---

## Team Members

- **Sharad Sharma** - Project Lead & Database Design
- **Adarsh Singh** - Backend & API Development
- **Vinay Pratap Singh** - Frontend & Analytics

---

## Submission Details

- **Project Name**: Crime Record Management System (CRMS)
- **Batch**: E4
- **Submitted to**: Prof. Ankur Gupta
- **Date**: April 5, 2026
- **Academic Year**: 2025-2026

---

## References

1. MySQL 8.0 Documentation
2. Flask Official Documentation
3. Scikit-learn Documentation
4. Pandas Documentation
5. JWT Authentication Best Practices
6. OWASP Security Guidelines

---

## License

This project is developed for educational purposes under the guidance of Prof. Ankur Gupta. All rights reserved.

---

**End of Documentation**
