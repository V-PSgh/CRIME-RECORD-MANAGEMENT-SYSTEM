-- Crime Record Management System - Database Schema
-- Team: Sharad Sharma, Adarsh Singh, Vinay Pratap Singh
-- Database: CRMS

CREATE DATABASE IF NOT EXISTS CRMS;
USE CRMS;

-- Admin/Officer Login Table
CREATE TABLE Login (
    login_id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(50) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    account_status ENUM('Active', 'Inactive', 'Suspended') DEFAULT 'Active',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    last_login TIMESTAMP NULL,
    officer_id INT NOT NULL,
    CONSTRAINT fk_login_officer FOREIGN KEY (officer_id) REFERENCES Officers(officer_id) ON DELETE CASCADE
);

-- Police Stations
CREATE TABLE PoliceStations (
    station_id INT PRIMARY KEY AUTO_INCREMENT,
    station_name VARCHAR(100) NOT NULL,
    location VARCHAR(150) NOT NULL,
    contact_phone VARCHAR(15),
    email VARCHAR(100),
    address TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Officers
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
    CONSTRAINT fk_officer_station FOREIGN KEY (station_id) REFERENCES PoliceStations(station_id) ON DELETE RESTRICT
);

-- Crime Types/Categories
CREATE TABLE CrimeTypes (
    crime_type_id INT PRIMARY KEY AUTO_INCREMENT,
    crime_name VARCHAR(100) NOT NULL UNIQUE,
    description TEXT,
    severity_level ENUM('Low', 'Medium', 'High', 'Critical') DEFAULT 'Medium',
    ipc_section VARCHAR(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Crime Locations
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

-- Victims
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

-- Suspects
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

-- FIRs (First Information Report)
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
    CONSTRAINT fk_fir_crime_type FOREIGN KEY (crime_type_id) REFERENCES CrimeTypes(crime_type_id) ON DELETE RESTRICT,
    CONSTRAINT fk_fir_location FOREIGN KEY (location_id) REFERENCES CrimeLocations(location_id) ON DELETE RESTRICT,
    CONSTRAINT fk_fir_officer FOREIGN KEY (officer_id) REFERENCES Officers(officer_id) ON DELETE RESTRICT,
    CONSTRAINT fk_fir_station FOREIGN KEY (station_id) REFERENCES PoliceStations(station_id) ON DELETE RESTRICT
);


-- Case Status/Progress
CREATE TABLE CaseStatus (
    case_status_id INT PRIMARY KEY AUTO_INCREMENT,
    fir_id INT NOT NULL,
    status ENUM('Filed', 'Under Investigation', 'Surveillance', 'Arrest Warrant Issued', 'Arrested', 'Charge Sheet Filed', 'Court Trial', 'Closed', 'Acquitted') DEFAULT 'Filed',
    status_date DATE NOT NULL,
    notes TEXT,
    updated_by INT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_case_status_fir FOREIGN KEY (fir_id) REFERENCES FIRs(fir_id) ON DELETE CASCADE,
    CONSTRAINT fk_case_status_officer FOREIGN KEY (updated_by) REFERENCES Officers(officer_id) ON DELETE RESTRICT
);


-- Indexes for Performance Optimization
CREATE INDEX idx_fir_date ON FIRs(fir_date);
CREATE INDEX idx_fir_status ON CaseStatus(status);
CREATE INDEX idx_fir_location ON FIRs(location_id);
CREATE INDEX idx_fir_crime_type ON FIRs(crime_type_id);
CREATE INDEX idx_suspect_status ON Suspects(status);
CREATE INDEX idx_victim_status ON Victims(status);
CREATE INDEX idx_officer_station ON Officers(station_id);
CREATE INDEX idx_login_username ON Login(username);
CREATE INDEX idx_fir_officer ON FIRs(officer_id);
