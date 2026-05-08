# Crime Record Management System
# Sample Data for Testing

## Police Stations Sample Data

INSERT INTO PoliceStations (station_name, location, contact_phone, email, address) VALUES
('Central Police Station', 'Downtown', '011-2341234', 'central@police.gov', '123 Main Street, City Center'),
('North Police Station', 'North District', '011-2352345', 'north@police.gov', '456 North Avenue, North Area'),
('South Police Station', 'South District', '011-2363456', 'south@police.gov', '789 South Road, South Area'),
('East Police Station', 'East District', '011-2374567', 'east@police.gov', '321 East Lane, East Area');

## Officers Sample Data

INSERT INTO Officers (officer_name, badge_number, rank, role, station_id, contact_number, email, joining_date, status) VALUES
('Inspector Rajesh Kumar', 'INS001', 'Inspector', 'Inspector', 1, '9876543210', 'rajesh@police.gov', '2015-06-01', 'Active'),
('SI Priya Singh', 'SI001', 'Sub-Inspector', 'Inspector', 2, '9876543211', 'priya@police.gov', '2016-08-15', 'Active'),
('Constable Arjun Patel', 'CON001', 'Constable', 'Officer', 1, '9876543212', 'arjun@police.gov', '2019-01-10', 'Active'),
('Constable Vikram Shah', 'CON002', 'Constable', 'Officer', 3, '9876543213', 'vikram@police.gov', '2020-03-20', 'Active');

## Login Credentials Sample

-- Password: password123 (hashed)
INSERT INTO Login (username, password_hash, email, account_status, officer_id) VALUES
('inspector01', '$2b$12$...hash_here...', 'rajesh@police.gov', 'Active', 1),
('si01', '$2b$12$...hash_here...', 'priya@police.gov', 'Active', 2),
('officer01', '$2b$12$...hash_here...', 'arjun@police.gov', 'Active', 3),
('officer02', '$2b$12$...hash_here...', 'vikram@police.gov', 'Active', 4);

## Crime Types Sample Data

INSERT INTO CrimeTypes (crime_name, description, severity_level, ipc_section) VALUES
('Theft', 'Unauthorized taking of property', 'Low', '379'),
('Burglary', 'Breaking and entering with intent to steal', 'High', '454'),
('Assault', 'Physical attack on person', 'Medium', '323'),
('Robbery', 'Theft with force or intimidation', 'High', '390'),
('Murder', 'Unlawful killing of a person', 'Critical', '302'),
('Rape', 'Sexual assault', 'Critical', '376'),
('Fraud', 'Deception for personal gain', 'Medium', '420'),
('Drug Trafficking', 'Illegal drug distribution', 'High', '21-NDPS');

## Crime Locations Sample Data

INSERT INTO CrimeLocations (location_name, district, city, state, pincode, latitude, longitude) VALUES
('Downtown Market', 'Central', 'Delhi', 'Delhi', '110001', 28.6358, 77.2245),
('Industrial Area', 'North', 'Delhi', 'Delhi', '110026', 28.7368, 77.1889),
('Residential Complex', 'South', 'Delhi', 'Delhi', 'South', '110030', 28.5244, 77.1855),
('Railway Station', 'East', 'Delhi', 'Delhi', '110052', 28.6431, 77.2545),
('Government Building', 'Central', 'Delhi', 'Delhi', '110001', 28.6139, 77.2090);

## Suspects Sample Data

INSERT INTO Suspects (first_name, last_name, date_of_birth, gender, contact_number, address, risk_level, status) VALUES
('Raj', 'Kumar', '1990-05-15', 'Male', '9988776655', 'Slum Area, Delhi', 'High', 'Wanted'),
('Priya', 'Sharma', '1992-08-22', 'Female', '9988776666', 'Apartment 5B, North Delhi', 'Medium', 'Arrested'),
('Arun', 'Singh', '1988-03-10', 'Male', '9988776677', 'Village XYZ', 'Low', 'Released'),
('Deepak', 'Gupta', '1995-12-01', 'Male', '9988776688', 'Street 10, Downtown', 'Critical', 'Wanted');

## Victims Sample Data

INSERT INTO Victims (first_name, last_name, date_of_birth, gender, contact_number, email, address, status) VALUES
('Neha', 'Verma', '1991-07-14', 'Female', '9911223344', 'neha.v@email.com', 'Block 2, South Delhi', 'Active'),
('Rahul', 'Jain', '1985-04-20', 'Male', '9911223345', 'rahul.j@email.com', 'Apartment 101, Central', 'Active'),
('Simran', 'Malhotra', '1994-09-30', 'Female', '9911223346', 'simran.m@email.com', 'House 42, East Delhi', 'Recovered');

## FIRs Sample Data

INSERT INTO FIRs (fir_number, fir_date, crime_type_id, location_id, description, officer_id, station_id) VALUES
('FIR/2026/001', '2026-03-15', 2, 1, 'Burglary at downtown jewelry store. Multiple items stolen.', 1, 1),
('FIR/2026/002', '2026-03-20', 1, 2, 'Motorcycle theft from industrial area parking.', 3, 2),
('FIR/2026/003', '2026-03-25', 3, 3, 'Assault in residential area between neighbors.', 4, 3);


## Case Status Sample Data

INSERT INTO CaseStatus (fir_id, status, status_date, notes, updated_by) VALUES
(1, 'Filed', '2026-03-15', 'Initial FIR filed at police station', 1),
(1, 'Under Investigation', '2026-03-16', 'Suspects identified and surveillance initiated', 1),
(2, 'Filed', '2026-03-20', 'FIR registered for motorcycle theft', 3),
(2, 'Under Investigation', '2026-03-21', 'CCTV footage being analyzed', 3);


