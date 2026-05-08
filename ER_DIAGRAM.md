# Crime Record Management System (CRMS)
## Entity-Relationship Diagram & System Architecture

### ER Diagram (Text Representation)

```
┌─────────────────────────────────────────────────────────────────┐
│                   CRMS DATABASE ARCHITECTURE                    │
└─────────────────────────────────────────────────────────────────┘

                        AUTHENTICATION LAYER
                              │
                        ┌─────▼─────┐
                        │   Login   │
                        │(username) │
                        └─────┬─────┘
                              │
                         (1:1)│
                              │
                        ┌─────▼────────┐
                        │  PoliceStations
                        │   (HQ Level)
                        └─────┬────────┘
                              │
                         (1:N)│
                              │
                        ┌─────▼────────┐
                        │  Officers    │
                        │  (Personnel) │
                        └─────┬────────┘
                              │
                    ┌─────────┼─────────┐
                    │         │         │
              (1:N) │    (1:N)│    (1:N)│
                    │         │         │
        ┌───────────▼──┐ ┌────▼────┐ ┌─▼──────────┐
        │    FIRs      │ │Evidence │ │CaseStatus  │
        │(Crime Cases) │ │(Proof)  │ │(Progress)  │
        └───┬──────┬───┘ └────▲────┘ └────▲───────┘
            │      │          │           │
            │      │         (M:1)       (M:1)
            │      │          │           │
        (M:N)   (M:N)         │           │
            │      │          │           │
    ┌───────▼──┐ ┌──▼─────┐   │           │
    │ Suspects │ │Victims │   │           │
    │(Accused) │ │(Harmed)│   │           │
    └──────────┘ └────────┘   │           │
            │         │        │           │
        (M:N)    (M:N)        │           │
            │         │        │           │
    ┌───────▼─────────▼───┐   │           │
    │   FIR_Suspects      │   │           │
    │   FIR_Victims       │───┘           │
    │ (Junction Tables)   │               │
    └─────────────────────┘               │
                                          │
                        ┌─────────────────▼──────┐
                        │  Entity Relationships  │
                        └────────────────────────┘


CLASSIFICATION LAYER (Reference Data)
            │
    ┌───────┼─────────┐
    │       │         │
(1:N)  (1:N)   (1:N)
    │       │         │
┌───▼──┐ ┌──▼──────┐ ┌──▼──────────┐
│Crime │ │Locations│ │CrimeAnalytics│
│Types │ │(Geography
) │ │(ML Results)  │
└──────┘ └─────────┘ └──────────────┘
```

### Relationship Summary

#### Core Entities

1. **PoliceStations** (One Police Station)
   - has many → Officers
   - has many → FIRs (filed at station)

2. **Officers** (Police Personnel)
   - work at → ONE PoliceStation
   - create → many FIRs
   - file → many CaseStatus updates
   - collect → many Evidence items
   - have → ONE Login account

3. **Login** (Authentication)
   - links to → ONE Officer
   - provides access for → Officer

#### Case Management

4. **FIRs** (First Information Report)
   - filed at → ONE PoliceStation
   - filed by → ONE Officer
   - classified as → ONE CrimeType
   - occurred at → ONE CrimeLocation
   - involves → many Suspects (M:N via FIR_Suspects)
   - affects → many Victims (M:N via FIR_Victims)
   - has → many Evidence items
   - has → many CaseStatus records

5. **CaseStatus**
   - tracks progress of → ONE FIR
   - updated by → ONE Officer
   - has many records per FIR (status history)

6. **Evidence**
   - belongs to → ONE FIR
   - collected by → ONE Officer
   - shows chain of custody through status

#### People

7. **Suspects** (Accused Persons)
   - involved in → many FIRs (M:N via FIR_Suspects)
   - has risk level assigned
   - tracked with → confidence scores

8. **Victims** (Harmed Persons)
   - affected by → many FIRs (M:N via FIR_Victims)
   - has injury severity tracked
   - linked to crime type via FIR

#### Classification

9. **CrimeTypes** (Crime Categories)
   - classifies → many FIRs
   - has → severity level
   - linked with → IPC sections

10. **CrimeLocations** (Geography)
    - location for → many FIRs
    - has → geographic coordinates
    - used for → hotspot analysis

#### Analytics

11. **CrimeAnalytics**
    - aggregates → CrimeType data
    - aggregates → Location data
    - stores → ML prediction results

### Key Relationships (Multiplicity)

| Entity1 | Relationship | Entity2 | Type |
|---------|-------------|---------|------|
| PoliceStations | has | Officers | 1:N |
| Officers | file | FIRs | 1:N |
| Officers | update | CaseStatus | 1:N |
| Officers | collect | Evidence | 1:N |
| Officers | have | Login | 1:1 |
| FIRs | classified as | CrimeTypes | N:1 |
| FIRs | occurred at | CrimeLocations | N:1 |
| FIRs | involve | Suspects | M:N |
| FIRs | affect | Victims | M:N |
| FIRs | contain | Evidence | 1:N |
| FIRs | tracked by | CaseStatus | 1:N |

### Data Flow

```
Officer logs in
    ↓
[Login] ← verified against [Officers]
    ↓
Officer files FIR
    ↓
[FIRs] created → linked to [CrimeTypes], [CrimeLocations]
    ↓
Officer links suspects/victims
    ↓
[FIR_Suspects], [FIR_Victims] junction tables updated
    ↓
Evidence collected
    ↓
[Evidence] records created
    ↓
Case progresses
    ↓
[CaseStatus] records added (creates history)
    ↓
Analytics processed
    ↓
[CrimeAnalytics] updated with predictions
```

### Cardinality Notation

- **1:1** - One-to-One (Officer has one Login)
- **1:N** - One-to-Many (Officer creates many FIRs)
- **M:N** - Many-to-Many (FIRs involve many Suspects, Suspects in many FIRs)
- **N:1** - Many-to-One (Many FIRs have one CrimeType)

### Normalization Status

**Database is in 3NF (Third Normal Form)**:
- ✓ No repeating groups
- ✓ All nonkey attributes depend on primary key
- ✓ No transitive dependencies
- ✓ Use of junction tables for M:N relationships

### Foreign Key Relationships

```
Login.officer_id → Officers.officer_id (1:1)
Officers.station_id → PoliceStations.station_id (N:1)
FIRs.officer_id → Officers.officer_id (N:1)
FIRs.station_id → PoliceStations.station_id (N:1)
FIRs.crime_type_id → CrimeTypes.crime_type_id (N:1)
FIRs.location_id → CrimeLocations.location_id (N:1)
FIR_Suspects.fir_id → FIRs.fir_id (N:1)
FIR_Suspects.suspect_id → Suspects.suspect_id (N:1)
FIR_Victims.fir_id → FIRs.fir_id (N:1)
FIR_Victims.victim_id → Victims.victim_id (N:1)
Evidence.fir_id → FIRs.fir_id (N:1)
Evidence.collected_by → Officers.officer_id (N:1)
CaseStatus.fir_id → FIRs.fir_id (N:1)
CaseStatus.updated_by → Officers.officer_id (N:1)
CrimeAnalytics.crime_type_id → CrimeTypes.crime_type_id (N:1)
CrimeAnalytics.location_id → CrimeLocations.location_id (N:1)
```

### System Architecture Layers

```
┌────────────────────────────────────────┐
│      Frontend Layer (UI/UX)            │
│  HTML/CSS/JavaScript - React-ready     │
└────────────────────────────────────────┘
                    ↓
┌────────────────────────────────────────┐
│      API Layer (REST)                  │
│  Flask with JWT Authentication         │
└────────────────────────────────────────┘
                    ↓
┌────────────────────────────────────────┐
│      Business Logic Layer              │
│  Data Validation, Rules, Analytics     │
└────────────────────────────────────────┘
                    ↓
┌────────────────────────────────────────┐
│      Data Access Layer (DAO)           │
│  MySQL Connector, Query Builders       │
└────────────────────────────────────────┘
                    ↓
┌────────────────────────────────────────┐
│      Database Layer                    │
│  MySQL (13 Tables + Junction Tables)   │
└────────────────────────────────────────┘
```

### Sample Query Patterns

#### Get FIR with all related data:
```sql
SELECT f.*, ct.crime_name, cl.location_name, o.officer_name,
       GROUP_CONCAT(DISTINCT s.first_name) as suspects,
       GROUP_CONCAT(DISTINCT v.first_name) as victims,
       cs.status
FROM FIRs f
JOIN CrimeTypes ct ON f.crime_type_id = ct.crime_type_id
JOIN CrimeLocations cl ON f.location_id = cl.location_id
JOIN Officers o ON f.officer_id = o.officer_id
LEFT JOIN FIR_Suspects fs ON f.fir_id = fs.fir_id
LEFT JOIN Suspects s ON fs.suspect_id = s.suspect_id
LEFT JOIN FIR_Victims fv ON f.fir_id = fv.fir_id
LEFT JOIN Victims v ON fv.victim_id = v.victim_id
LEFT JOIN CaseStatus cs ON f.fir_id = cs.fir_id
WHERE f.fir_id = ?
GROUP BY f.fir_id;
```

#### Get officer's case load:
```sql
SELECT o.officer_name, COUNT(f.fir_id) as case_count,
       COUNT(CASE WHEN cs.status != 'Closed' THEN 1 END) as active_cases
FROM Officers o
LEFT JOIN FIRs f ON o.officer_id = f.officer_id
LEFT JOIN CaseStatus cs ON f.fir_id = cs.fir_id
WHERE o.station_id = ?
GROUP BY o.officer_id;
```

---

This ER Diagram provides the conceptual foundation for the entire CRMS system, ensuring data integrity, efficient querying, and scalability.
