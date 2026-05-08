# CRMS - Complete API Documentation

## Base URL
```
http://localhost:5000
```

## Authentication
All endpoints (except `/api/auth/login`) require JWT token in Authorization header:
```
Authorization: Bearer <JWT_TOKEN>
```

---

## 1. Authentication Endpoints

### 1.1 User Login
**Endpoint:** `POST /api/auth/login`

**Description:** Authenticate user and receive JWT token

**Request Body:**
```json
{
  "username": "officer01",
  "password": "password123",
  "station_id": 1
}
```

**Response (Success):**
```json
{
  "message": "Login successful",
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "user_id": 1,
  "officer_name": "Inspector Rajesh Kumar",
  "role": "Inspector"
}
```

**Response (Failure):**
```json
{
  "message": "Invalid credentials"
}
```

**Status Codes:**
- 200: Login successful
- 400: Missing credentials
- 401: Invalid credentials
- 403: Account suspended

---

## 2. Dashboard Endpoints

### 2.1 Get Dashboard Statistics
**Endpoint:** `GET /api/dashboard/stats`

**Description:** Retrieve overview statistics for dashboard

**Response:**
```json
{
  "total_firs": 145,
  "active_cases": 32,
  "total_suspects": 87,
  "closed_cases": 56,
  "recent_firs": [
    {
      "fir_id": 1,
      "fir_number": "FIR/2026/001",
      "fir_date": "2026-04-01",
      "crime_type": "Theft",
      "location": "Downtown",
      "status": "Under Investigation"
    }
  ]
}
```

**Status Codes:**
- 200: Success
- 401: Unauthorized
- 500: Server error

---

## 3. FIR Management Endpoints

### 3.1 List All FIRs
**Endpoint:** `GET /api/fir/list`

**Description:** Retrieve all FIRs with basic details

**Query Parameters:**
- `limit`: Number of records (default: 100)
- `offset`: Pagination offset (default: 0)
- `status`: Filter by case status
- `from_date`: Filter FIRs from date (YYYY-MM-DD)
- `to_date`: Filter FIRs to date (YYYY-MM-DD)

**Response:**
```json
[
  {
    "fir_id": 1,
    "fir_number": "FIR/2026/001",
    "fir_date": "2026-04-01",
    "crime_type": "Theft",
    "location": "Downtown",
    "officer_name": "Inspector Rajesh",
    "status": "Under Investigation"
  },
  {...}
]
```

### 3.2 Create New FIR
**Endpoint:** `POST /api/fir/create`

**Description:** File a new FIR

**Request Body:**
```json
{
  "fir_number": "FIR/2026/146",
  "fir_date": "2026-04-05",
  "crime_type_id": 2,
  "location_id": 1,
  "description": "Detailed description of the crime",
  "victim_id": 10,
  "suspect_id": 25
}
```

**Response (Success):**
```json
{
  "message": "FIR created successfully",
  "fir_id": 146
}
```

**Response (Failure):**
```json
{
  "message": "Failed to create FIR",
  "details": "Missing required fields"
}
```

### 3.3 Get FIR Details
**Endpoint:** `GET /api/fir/<fir_id>`

**Description:** Get detailed information about specific FIR

**Response:**
```json
{
  "fir_id": 1,
  "fir_number": "FIR/2026/001",
  "fir_date": "2026-04-01",
  "crime_type": "Theft",
  "location": "Downtown",
  "description": "Detailed crime description",
  "officer_name": "Inspector Rajesh",
  "suspects": [
    {
      "suspect_id": 1,
      "name": "Raj Kumar",
      "involvement_type": "Primary Suspect",
      "confidence_level": 85
    }
  ],
  "victims": [
    {
      "victim_id": 1,
      "name": "John Doe",
      "injury_severity": "Minor"
    }
  ],
  "evidence": [...],
  "case_status_history": [...]
}
```

### 3.4 Update FIR
**Endpoint:** `PUT /api/fir/<fir_id>`

**Description:** Update FIR details

**Request Body:**
```json
{
  "description": "Updated description",
  "crime_type_id": 3,
  "location_id": 2
}
```

### 3.5 Delete FIR
**Endpoint:** `DELETE /api/fir/<fir_id>`

**Description:** Delete a FIR (admin only)

**Response:**
```json
{
  "message": "FIR deleted successfully"
}
```

---

## 4. Suspect Management Endpoints

### 4.1 List All Suspects
**Endpoint:** `GET /api/suspect/list`

**Query Parameters:**
- `status`: Filter by status (Wanted, Arrested, Released, Acquitted)
- `risk_level`: Filter by risk level (Low, Medium, High, Critical)
- `search`: Search by name

**Response:**
```json
[
  {
    "suspect_id": 1,
    "first_name": "Raj",
    "last_name": "Kumar",
    "date_of_birth": "1990-05-15",
    "gender": "Male",
    "contact_number": "9876543210",
    "risk_level": "High",
    "status": "Wanted",
    "criminal_history": "Multiple theft cases"
  }
]
```

### 4.2 Create New Suspect
**Endpoint:** `POST /api/suspect/create`

**Request Body:**
```json
{
  "first_name": "Arjun",
  "last_name": "Singh",
  "date_of_birth": "1988-03-20",
  "gender": "Male",
  "contact_number": "9876543210",
  "address": "123 Street, City",
  "id_proof_type": "Aadhaar",
  "id_proof_number": "123456789012",
  "criminal_history": "Theft, burglary records",
  "risk_level": "Medium",
  "status": "Wanted"
}
```

**Response:**
```json
{
  "message": "Suspect created successfully",
  "suspect_id": 88
}
```

### 4.3 Update Suspect
**Endpoint:** `PUT /api/suspect/<suspect_id>`

**Request Body:**
```json
{
  "status": "Arrested",
  "risk_level": "High"
}
```

### 4.4 Get Suspect Details
**Endpoint:** `GET /api/suspect/<suspect_id>`

**Response includes:** Full profile, linked FIRs, criminal history details

### 4.5 Link Suspect to FIR
**Endpoint:** `POST /api/suspect/<suspect_id>/link-fir`

**Request Body:**
```json
{
  "fir_id": 1,
  "involvement_type": "Primary Suspect",
  "confidence_level": 85
}
```

---

## 5. Victim Management Endpoints

### 5.1 List All Victims
**Endpoint:** `GET /api/victim/list`

**Query Parameters:**
- `status`: Filter by status
- `search`: Search by name

### 5.2 Create New Victim
**Endpoint:** `POST /api/victim/create`

**Request Body:**
```json
{
  "first_name": "John",
  "last_name": "Doe",
  "date_of_birth": "1985-07-14",
  "gender": "Male",
  "contact_number": "9911223344",
  "email": "john@email.com",
  "address": "Block 2, South Delhi",
  "id_proof_type": "Passport",
  "id_proof_number": "AA12345678",
  "status": "Active"
}
```

### 5.3 Link Victim to FIR
**Endpoint:** `POST /api/victim/<victim_id>/link-fir`

**Request Body:**
```json
{
  "fir_id": 1,
  "injury_type": "Physical Assault",
  "injury_severity": "Moderate"
}
```

---

## 6. Officer Management Endpoints

### 6.1 List All Officers
**Endpoint:** `GET /api/officer/list`

**Query Parameters:**
- `station_id`: Filter by police station
- `rank`: Filter by rank
- `status`: Filter by employment status

**Response:**
```json
[
  {
    "officer_id": 1,
    "officer_name": "Inspector Rajesh Kumar",
    "badge_number": "INS001",
    "rank": "Inspector",
    "role": "Inspector",
    "station_name": "Central Police Station",
    "contact_number": "9876543210",
    "status": "Active",
    "joining_date": "2015-06-01"
  }
]
```

### 6.2 Create New Officer
**Endpoint:** `POST /api/officer/create`

**Request Body:**
```json
{
  "officer_name": "Constable Ramesh",
  "badge_number": "CON003",
  "rank": "Constable",
  "role": "Officer",
  "station_id": 1,
  "contact_number": "9876543214",
  "email": "ramesh@police.gov",
  "joining_date": "2021-05-15"
}
```

### 6.3 Update Officer Details
**Endpoint:** `PUT /api/officer/<officer_id>`

### 6.4 Get Officer Statistics
**Endpoint:** `GET /api/officer/<officer_id>/stats`

**Response:**
```json
{
  "total_firs_filed": 45,
  "active_cases": 12,
  "solved_cases": 28,
  "success_rate": "62%"
}
```

---

## 7. Case Status Endpoints

### 7.1 List Case Status
**Endpoint:** `GET /api/case-status/list`

**Query Parameters:**
- `status`: Filter by current status
- `from_date`: Date range start
- `to_date`: Date range end

**Response:**
```json
[
  {
    "case_status_id": 1,
    "fir_id": 1,
    "fir_number": "FIR/2026/001",
    "crime_name": "Theft",
    "status": "Under Investigation",
    "status_date": "2026-04-01",
    "updated_by": "Inspector Rajesh"
  }
]
```

### 7.2 Update Case Status
**Endpoint:** `PUT /api/case-status/<fir_id>`

**Request Body:**
```json
{
  "status": "Arrest Warrant Issued",
  "notes": "Warrant issued for main suspect",
  "status_date": "2026-04-05"
}
```

**Allowed Status Transitions:**
```
Filed → Under Investigation → Surveillance → 
Arrest Warrant Issued → Arrested → Charge Sheet Filed → 
Court Trial → Closed/Acquitted
```

### 7.3 Get Case Status History
**Endpoint:** `GET /api/case-status/<fir_id>/history`

**Response:**
```json
[
  {
    "status": "Filed",
    "status_date": "2026-04-01",
    "notes": "Initial report",
    "updated_by": "Officer Name"
  },
  {
    "status": "Under Investigation",
    "status_date": "2026-04-02",
    "notes": "Investigation started",
    "updated_by": "Inspector Name"
  }
]
```

---

## 8. Evidence Endpoints

### 8.1 List Evidence for FIR
**Endpoint:** `GET /api/evidence/<fir_id>`

### 8.2 Add Evidence
**Endpoint:** `POST /api/evidence/create`

**Request Body:**
```json
{
  "fir_id": 1,
  "evidence_type": "Weapon",
  "description": "Crowbar used in burglary",
  "location_found": "Crime Scene",
  "date_collected": "2026-04-15",
  "storage_location": "Evidence Locker A1"
}
```

### 8.3 Update Evidence Status
**Endpoint:** `PUT /api/evidence/<evidence_id>`

**Request Body:**
```json
{
  "status": "Tested",
  "notes": "DNA analysis completed"
}
```

**Status Values:** Collected, In Transit, Stored, Tested, Discarded

---

## 9. Analytics Endpoints

### 9.1 Get Crime Distribution
**Endpoint:** `GET /api/analytics/crime-distribution`

**Query Parameters:**
- `time_period`: daily, weekly, monthly, yearly
- `from_date`: Start date
- `to_date`: End date

**Response:**
```json
{
  "by_crime_type": {
    "Theft": 45,
    "Burglary": 32,
    "Assault": 28
  },
  "by_location": {
    "Downtown": 50,
    "Industrial Area": 30,
    "Residential": 25
  },
  "by_severity": {
    "Low": 40,
    "Medium": 45,
    "High": 15,
    "Critical": 5
  }
}
```

### 9.2 Get Crime Trends
**Endpoint:** `GET /api/analytics/trends`

**Response:**
```json
{
  "monthly_trend": [
    {"month": "February", "count": 120},
    {"month": "March", "count": 135},
    {"month": "April", "count": 145}
  ],
  "trend_direction": "increasing",
  "growth_rate": "2.1%"
}
```

### 9.3 Get Crime Hotspots
**Endpoint:** `GET /api/analytics/hotspots`

**Response:**
```json
{
  "high_risk_locations": [
    {
      "location": "Downtown",
      "crime_count": 50,
      "risk_score": 0.85,
      "coordinates": {"lat": 28.6358, "lng": 77.2245}
    }
  ],
  "recommendation": "Increase patrol in identified areas"
}
```

---

## 10. Prediction Endpoints

### 10.1 Run Crime Prediction
**Endpoint:** `POST /api/prediction/run`

**Request Body (Optional):**
```json
{
  "prediction_days": 30,
  "focus_area": "Downtown"
}
```

**Response:**
```json
{
  "high_risk_locations": ["Downtown", "Industrial Area"],
  "peak_hours": ["20:00-22:00", "14:00-16:00"],
  "predicted_crime_rate": 85,
  "recommended_patrol_intensity": "High",
  "analysis_timestamp": "2026-04-05T10:30:00Z"
}
```

### 10.2 Get Prediction Report
**Endpoint:** `GET /api/prediction/report`

**Query Parameters:**
- `report_type`: summary, detailed, forecast
- `format`: json, pdf

---

## Error Response Format

All error responses follow this format:

```json
{
  "success": false,
  "message": "Error description",
  "error_code": "ERROR_CODE",
  "timestamp": "2026-04-05T10:30:00Z",
  "details": {
    "field": "Additional error details"
  }
}
```

## Common Error Codes

| Code | Message | Status |
|------|---------|--------|
| AUTH_INVALID | Invalid credentials | 401 |
| AUTH_EXPIRED | Token expired | 401 |
| AUTH_MISSING | Missing authorization | 401 |
| NOT_FOUND | Resource not found | 404 |
| VALIDATION_ERROR | Input validation failed | 400 |
| UNAUTHORIZED | Not authorized | 403 |
| SERVER_ERROR | Internal server error | 500 |

---

## Rate Limiting

- 100 requests per minute per user
- Headers returned:
  - `X-RateLimit-Limit`: 100
  - `X-RateLimit-Remaining`: Remaining requests
  - `X-RateLimit-Reset`: Unix timestamp of reset time

---

## Pagination

List endpoints support pagination:

**Query Parameters:**
- `limit`: Results per page (1-100, default: 20)
- `offset`: Start position (default: 0)

**Response Format:**
```json
{
  "data": [...],
  "pagination": {
    "total": 150,
    "limit": 20,
    "offset": 0,
    "pages": 8
  }
}
```

---

This API provides complete functionality for the CRMS system with secure authentication, comprehensive data management, and advanced analytics capabilities.
