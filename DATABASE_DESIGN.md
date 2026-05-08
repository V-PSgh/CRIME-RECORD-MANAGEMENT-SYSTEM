# Database Design Documentation

## Crime Record Management System - Database Design

### Design Principles

1. **Normalization**: Database is normalized to 3NF to eliminate redundancy
2. **Referential Integrity**: Foreign keys enforce data consistency
3. **Scalability**: Proper indexing for efficient queries
4. **Security**: Encrypted passwords, role-based constraints
5. **Audit Trail**: Timestamps for all create/update operations

---

## Entity Relationship Model

### Core Entities

#### ADMIN/LOGIN SYSTEM
```
LOGIN TABLE (Authentication)
├── Manages officer access and credentials
└── Links to Officers via officer_id
```

#### HIERARCHICAL STRUCTURE
```
POLICE STATIONS
├── Officers (with roles: Inspector, Officer, Admin)
│   └── Login credentials
└── FIRs (filed from specific stations)
```

#### CRIME MANAGEMENT
```
FIRs (First Information Reports)
├── Linked to CrimeTypes (severity: Low/Medium/High/Critical)
├── Linked to CrimeLocations (geographic data)
├── Linked to Suspects (via FIR_Suspects junction table)
├── Linked to Victims (via FIR_Victims junction table)
├── Linked to Evidence
└── Linked to CaseStatus (progress tracking)
```

---

## Detailed Table Specifications

### 1. PoliceStations
**Purpose**: Store police station information
```sql
CREATE TABLE PoliceStations (
    station_id INT PRIMARY KEY AUTO_INCREMENT,
    station_name VARCHAR(100) NOT NULL,
    location VARCHAR(150) NOT NULL,
    contact_phone VARCHAR(15),
    email VARCHAR(100),
    address TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

**Key Fields**:
- `station_id`: Unique identifier
- `station_name`: Name of police station
- `location`: Primary jurisdiction area
- `contact_phone`: Emergency/main contact

**Indexes**: 
- PRIMARY KEY on station_id
- INDEX on station_name for quick lookup

---

### 2. Officers
**Purpose**: Manage police personnel
```sql
CREATE TABLE Officers (
    officer_id INT PRIMARY KEY AUTO_INCREMENT,
    officer_name VARCHAR(100) NOT NULL,
    badge_number VARCHAR(50) UNIQUE NOT NULL,
    rank VARCHAR(50) NOT NULL,
    role ENUM('Inspector', 'Officer', 'Admin') DEFAULT 'Officer',
    station_id INT NOT NULL,
    contact_number VARCHAR(15),
    email VARCHAR(100),
    joining_date DATE,
    status ENUM('Active', 'On Leave', 'Retired') DEFAULT 'Active',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (station_id) REFERENCES PoliceStations(station_id) ON DELETE RESTRICT
);
```

**Key Fields**:
- `badge_number`: Unique identification number
- `rank`: Police rank (Constable, SI, Inspector, etc.)
- `role`: System role for access control
- `status`: Current employment status

**Access Control**:
- Admin: Full system access
- Inspector: Station-level management
- Officer: Case investigation only

---

### 3. Login
**Purpose**: Authentication and authorization
```sql
CREATE TABLE Login (
    login_id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(50) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    account_status ENUM('Active', 'Inactive', 'Suspended') DEFAULT 'Active',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    last_login TIMESTAMP NULL,
    officer_id INT NOT NULL,
    FOREIGN KEY (officer_id) REFERENCES Officers(officer_id) ON DELETE CASCADE
);
```

**Security Features**:
- Passwords stored as bcrypt hashes
- Account suspension capability
- Last login tracking

---

### 4. CrimeTypes
**Purpose**: Categorical classification of crimes
```sql
CREATE TABLE CrimeTypes (
    crime_type_id INT PRIMARY KEY AUTO_INCREMENT,
    crime_name VARCHAR(100) NOT NULL UNIQUE,
    description TEXT,
    severity_level ENUM('Low', 'Medium', 'High', 'Critical') DEFAULT 'Medium',
    ipc_section VARCHAR(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

**Severity Levels**:
- Low: Minor theft, trespassing
- Medium: Burglary, assault
- High: Armed robbery, serious assault
- Critical: Murder, terrorism

**IPC Section**: Indian Penal Code reference for legal classification

---

### 5. CrimeLocations
**Purpose**: Geographic database of crime locations
```sql
CREATE TABLE CrimeLocations (
    location_id INT PRIMARY KEY AUTO_INCREMENT,
    location_name VARCHAR(150) NOT NULL,
    district VARCHAR(100),
    city VARCHAR(100),
    state VARCHAR(100),
    pincode VARCHAR(10),
    latitude DECIMAL(10, 8),
    longitude DECIMAL(11, 8),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

**Geographic Data**:
- Latitude/Longitude: For mapping and hotspot analysis
- District/City/State: Administrative hierarchy
- Pincode: Postal code for jurisdiction

**Usage**: Crime hotspot prediction, geographic analytics

---

### 6. Suspects
**Purpose**: Maintain criminal database
```sql
CREATE TABLE Suspects (
    suspect_id INT PRIMARY KEY AUTO_INCREMENT,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    date_of_birth DATE,
    gender ENUM('Male', 'Female', 'Other') NOT NULL,
    contact_number VARCHAR(15),
    address TEXT,
    id_proof_type VARCHAR(50),
    id_proof_number VARCHAR(100) UNIQUE,
    criminal_history TEXT,
    risk_level ENUM('Low', 'Medium', 'High', 'Critical') DEFAULT 'Medium',
    status ENUM('Wanted', 'Arrested', 'Released', 'Acquitted') DEFAULT 'Wanted',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

**Risk Assessment**:
- Low: First-time offender, non-violent
- Medium: Repeat offender, minor crimes
- High: Violent history, active criminal
- Critical: Dangerous, high priority arrest

**Status Tracking**:
- Wanted: Active warrant issued
- Arrested: In custody
- Released: Released on bail/bond
- Acquitted: Court acquitted

---

### 7. Victims
**Purpose**: Record victim information
```sql
CREATE TABLE Victims (
    victim_id INT PRIMARY KEY AUTO_INCREMENT,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    date_of_birth DATE,
    gender ENUM('Male', 'Female', 'Other') NOT NULL,
    contact_number VARCHAR(15),
    email VARCHAR(100),
    address TEXT,
    id_proof_type VARCHAR(50),
    id_proof_number VARCHAR(100) UNIQUE,
    status ENUM('Active', 'Deceased', 'Recovered') DEFAULT 'Active',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

**Status**:
- Active: Living victim, ongoing support
- Deceased: Victim died in incident
- Recovered: Victim recovered from injuries

---

### 8. FIRs
**Purpose**: Core business entity - First Information Report
```sql
CREATE TABLE FIRs (
    fir_id INT PRIMARY KEY AUTO_INCREMENT,
    fir_number VARCHAR(50) UNIQUE NOT NULL,
    fir_date DATE NOT NULL,
    crime_type_id INT NOT NULL,
    location_id INT NOT NULL,
    description TEXT NOT NULL,
    officer_id INT NOT NULL,
    station_id INT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (crime_type_id) REFERENCES CrimeTypes(crime_type_id) ON DELETE RESTRICT,
    FOREIGN KEY (location_id) REFERENCES CrimeLocations(location_id) ON DELETE RESTRICT,
    FOREIGN KEY (officer_id) REFERENCES Officers(officer_id) ON DELETE RESTRICT,
    FOREIGN KEY (station_id) REFERENCES PoliceStations(station_id) ON DELETE RESTRICT
);
```

**Fields**:
- `fir_number`: Unique FIR identifier (e.g., FIR/2026/001)
- `fir_date`: Date crime occurred
- `description`: Detailed crime description
- `created_at`: When FIR was filed
- `updated_at`: Last modification

---

### 9. FIR_Suspects (Junction Table)
**Purpose**: Link FIRs to Suspects (many-to-many)
```sql
CREATE TABLE FIR_Suspects (
    fir_suspect_id INT PRIMARY KEY AUTO_INCREMENT,
    fir_id INT NOT NULL,
    suspect_id INT NOT NULL,
    involvement_type VARCHAR(100),
    confidence_level INT CHECK (confidence_level >= 0 AND confidence_level <= 100),
    FOREIGN KEY (fir_id) REFERENCES FIRs(fir_id) ON DELETE CASCADE,
    FOREIGN KEY (suspect_id) REFERENCES Suspects(suspect_id) ON DELETE CASCADE,
    UNIQUE KEY unique_fir_suspect (fir_id, suspect_id)
);
```

**Data**:
- `involvement_type`: Role in crime (perpetrator, accomplice, witness)
- `confidence_level`: Degree of certainty (0-100%)

---

### 10. FIR_Victims (Junction Table)
**Purpose**: Link FIRs to Victims (many-to-many)
```sql
CREATE TABLE FIR_Victims (
    fir_victim_id INT PRIMARY KEY AUTO_INCREMENT,
    fir_id INT NOT NULL,
    victim_id INT NOT NULL,
    injury_type VARCHAR(100),
    injury_severity ENUM('Minor', 'Moderate', 'Severe', 'Fatal') DEFAULT 'Moderate',
    FOREIGN KEY (fir_id) REFERENCES FIRs(fir_id) ON DELETE CASCADE,
    FOREIGN KEY (victim_id) REFERENCES Victims(victim_id) ON DELETE CASCADE,
    UNIQUE KEY unique_fir_victim (fir_id, victim_id)
);
```

**Injury Levels**:
- Minor: Bruises, scratches (treatment not required)
- Moderate: Fractures, cuts (medical treatment)
- Severe: Critical injuries (hospitalization)
- Fatal: Death resulting from crime

---

### 11. Evidence
**Purpose**: Track physical evidence
```sql
CREATE TABLE Evidence (
    evidence_id INT PRIMARY KEY AUTO_INCREMENT,
    fir_id INT NOT NULL,
    evidence_type VARCHAR(100) NOT NULL,
    description TEXT,
    location_found VARCHAR(150),
    date_collected DATE NOT NULL,
    collected_by INT NOT NULL,
    storage_location VARCHAR(100),
    status ENUM('Collected', 'In Transit', 'Stored', 'Tested', 'Discarded') DEFAULT 'Collected',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (fir_id) REFERENCES FIRs(fir_id) ON DELETE CASCADE,
    FOREIGN KEY (collected_by) REFERENCES Officers(officer_id) ON DELETE RESTRICT
);
```

**Evidence Types**:
- Weapon
- Document
- Digital media
- Biological sample
- Property

**Chain of Custody**: Status tracking ensures evidence integrity

---

### 12. CaseStatus
**Purpose**: Track case progression
```sql
CREATE TABLE CaseStatus (
    case_status_id INT PRIMARY KEY AUTO_INCREMENT,
    fir_id INT NOT NULL,
    status ENUM('Filed', 'Under Investigation', 'Surveillance', 'Arrest Warrant Issued', 
               'Arrested', 'Charge Sheet Filed', 'Court Trial', 'Closed', 'Acquitted') DEFAULT 'Filed',
    status_date DATE NOT NULL,
    notes TEXT,
    updated_by INT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (fir_id) REFERENCES FIRs(fir_id) ON DELETE CASCADE,
    FOREIGN KEY (updated_by) REFERENCES Officers(officer_id) ON DELETE RESTRICT
);
```

**Status Flow**:
```
Filed → Under Investigation → Surveillance → Arrest Warrant → 
Arrested → Charge Sheet → Court Trial → Closed/Acquitted
```

---

### 13. CrimeAnalytics
**Purpose**: Store computed analytics data
```sql
CREATE TABLE CrimeAnalytics (
    analytics_id INT PRIMARY KEY AUTO_INCREMENT,
    crime_type_id INT NOT NULL,
    location_id INT NOT NULL,
    crime_date DATE NOT NULL,
    frequency_count INT DEFAULT 1,
    predicted_risk_score DECIMAL(3, 2),
    seasonal_pattern VARCHAR(50),
    analysis_date DATE DEFAULT CURRENT_DATE,
    FOREIGN KEY (crime_type_id) REFERENCES CrimeTypes(crime_type_id) ON DELETE CASCADE,
    FOREIGN KEY (location_id) REFERENCES CrimeLocations(location_id) ON DELETE CASCADE
);
```

**Analytics Data**:
- `frequency_count`: Number of crimes of this type at this location
- `predicted_risk_score`: ML-derived risk metric
- `seasonal_pattern`: Summer, monsoon, winter patterns

---

## Query Performance Optimization

### Critical Indexes
```sql
CREATE INDEX idx_fir_date ON FIRs(fir_date);
CREATE INDEX idx_fir_status ON CaseStatus(status);
CREATE INDEX idx_fir_location ON FIRs(location_id);
CREATE INDEX idx_fir_crime_type ON FIRs(crime_type_id);
CREATE INDEX idx_suspect_status ON Suspects(status);
CREATE INDEX idx_victim_status ON Victims(status);
CREATE INDEX idx_officer_station ON Officers(station_id);
CREATE INDEX idx_login_username ON Login(username);
CREATE INDEX idx_fir_officer ON FIRs(officer_id);
```

### Query Optimization Strategies
1. Use EXPLAIN PLAN to analyze queries
2. Composite indexes for frequent WHERE + JOIN combinations
3. Partitioning for large tables by date/location
4. Archive old records (>2 years) to separate tables

---

## Data Backup & Recovery

### Backup Strategy
```bash
# Daily backup
mysqldump -u root -p CRMS > backup_$(date +%Y%m%d).sql

# Weekly full backup
mysqldump -u root -p --all-databases > full_backup.sql
```

### Recovery
```bash
mysql -u root -p CRMS < backup_file.sql
```

---

## Constraints & Business Rules

1. **One-to-Many**: Officer → Multiple FIRs
2. **Many-to-Many**: FIR ↔ Suspects (via FIR_Suspects)
3. **Many-to-Many**: FIR ↔ Victims (via FIR_Victims)
4. **Cascading Delete**: Case deletion removes evidence, status records
5. **Unique Constraints**: FIR numbers, ID proof numbers, usernames
6. **Check Constraints**: Confidence level (0-100), risk scores

---

## Access Control at Database Level

### Role-Based Permissions
```sql
-- Admin: Full access
GRANT ALL PRIVILEGES ON CRMS.* TO 'admin'@'localhost';

-- Inspector: Can view and modify cases in their station
GRANT SELECT, UPDATE, INSERT ON CRMS.* TO 'inspector'@'localhost';

-- Officer: Can view and create FIRs, limited updates
GRANT SELECT, INSERT ON CRMS.* TO 'officer'@'localhost';
```

---

## Conclusion

This database design provides a robust, scalable foundation for the CRMS system:
- **Organized**: Logical entity grouping
- **Efficient**: Proper indexing and normalization
- **Secure**: Access control and data integrity constraints
- **Auditable**: Timestamp tracking for all records
- **Maintainable**: Clear relationships and foreign keys

---
