# Crime Record Management System - Backend API
# Flask-based REST API for CRMS

from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity
from werkzeug.security import generate_password_hash, check_password_hash
import mysql.connector
from mysql.connector import Error
import os
from datetime import datetime, timedelta
import json

app = Flask(__name__)
CORS(app)

# Configuration
app.config['JWT_SECRET_KEY'] = 'your-secret-key-here-change-in-production'
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(hours=24)

jwt = JWTManager(app)

# Database Configuration
DB_CONFIG = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'user': os.getenv('DB_USER', 'root'),
    'password': os.getenv('DB_PASSWORD', ''),
    'database': 'CRMS'
}

def get_db_connection():
    """Create and return a database connection"""
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        return conn
    except Error as err:
        print(f"Database connection error: {err}")
        return None

# ============ AUTHENTICATION ENDPOINTS ============

@app.route('/api/auth/login', methods=['POST'])
def login():
    """Authenticate user and return JWT token"""
    data = request.get_json()
    
    if not data or not data.get('username') or not data.get('password'):
        return jsonify({'message': 'Missing username or password'}), 400
    
    conn = get_db_connection()
    if not conn:
        return jsonify({'message': 'Database connection failed'}), 500
    
    try:
        cursor = conn.cursor(dictionary=True)
        
        # Query login table
        query = """
            SELECT l.login_id, l.password_hash, l.account_status, o.officer_id, o.officer_name, o.role
            FROM Login l
            JOIN Officers o ON l.officer_id = o.officer_id
            WHERE l.username = %s
        """
        cursor.execute(query, (data['username'],))
        user = cursor.fetchone()
        
        if not user:
            return jsonify({'message': 'Invalid credentials'}), 401
        
        if user['account_status'] == 'Suspended':
            return jsonify({'message': 'Account is suspended'}), 403
        
        # Verify password
        if not check_password_hash(user['password_hash'], data['password']):
            return jsonify({'message': 'Invalid credentials'}), 401
        
        # Update last login
        update_query = "UPDATE Login SET last_login = NOW() WHERE login_id = %s"
        cursor.execute(update_query, (user['login_id'],))
        conn.commit()
        
        # Create JWT token
        access_token = create_access_token(identity=str(user['officer_id']))
        
        return jsonify({
            'message': 'Login successful',
            'token': access_token,
            'user_id': user['officer_id'],
            'officer_name': user['officer_name'],
            'role': user['role']
        }), 200
        
    except Error as err:
        print(f"Login error: {err}")
        return jsonify({'message': 'Login failed'}), 500
    finally:
        cursor.close()
        conn.close()

# ============ DASHBOARD ENDPOINTS ============

@app.route('/api/dashboard/stats', methods=['GET'])
@jwt_required()
def get_dashboard_stats():
    """Get dashboard statistics"""
    conn = get_db_connection()
    if not conn:
        return jsonify({'message': 'Database connection failed'}), 500
    
    try:
        cursor = conn.cursor(dictionary=True)
        
        # Total FIRs
        cursor.execute("""
            SELECT COUNT(*) as count FROM FIRs
        """)
        total_firs = cursor.fetchone()['count']
        
        # Active cases
        cursor.execute("""
            SELECT COUNT(DISTINCT c1.fir_id) as count 
            FROM CaseStatus c1
            INNER JOIN (SELECT fir_id, MAX(case_status_id) as max_id FROM CaseStatus GROUP BY fir_id) c2
            ON c1.case_status_id = c2.max_id
            WHERE c1.status IN ('Filed', 'Under Investigation', 'Surveillance')
        """)
        active_cases = cursor.fetchone()['count']
        
        # Total wanted suspects
        cursor.execute("""
            SELECT COUNT(*) as count FROM Suspects WHERE status = 'Wanted'
        """)
        total_suspects = cursor.fetchone()['count']
        
        # Closed cases
        cursor.execute("""
            SELECT COUNT(DISTINCT c1.fir_id) as count 
            FROM CaseStatus c1
            INNER JOIN (SELECT fir_id, MAX(case_status_id) as max_id FROM CaseStatus GROUP BY fir_id) c2
            ON c1.case_status_id = c2.max_id
            WHERE c1.status IN ('Closed', 'Acquitted')
        """)
        closed_cases = cursor.fetchone()['count']
        
        # Recent FIRs
        cursor.execute("""
            SELECT f.fir_id, f.fir_number, DATE_FORMAT(f.fir_date, '%Y-%m-%d') as fir_date, f.description, ct.crime_name AS crime_type, cl.location_name AS location,
                   cs.status, o.officer_name
            FROM FIRs f
            JOIN CrimeTypes ct ON f.crime_type_id = ct.crime_type_id
            JOIN CrimeLocations cl ON f.location_id = cl.location_id
            JOIN (
                SELECT c1.fir_id, c1.status FROM CaseStatus c1
                INNER JOIN (SELECT fir_id, MAX(case_status_id) as max_id FROM CaseStatus GROUP BY fir_id) c2
                ON c1.case_status_id = c2.max_id
            ) cs ON f.fir_id = cs.fir_id
            JOIN Officers o ON f.officer_id = o.officer_id
            ORDER BY f.fir_id DESC LIMIT 5
        """)
        recent_firs = cursor.fetchall()
        
        return jsonify({
            'total_firs': total_firs,
            'active_cases': active_cases,
            'total_suspects': total_suspects,
            'closed_cases': closed_cases,
            'recent_firs': recent_firs
        }), 200
        
    except Error as err:
        print(f"Error: {err}")
        return jsonify({'message': 'Failed to fetch stats'}), 500
    finally:
        cursor.close()
        conn.close()

# ============ FIR MANAGEMENT ENDPOINTS ============

@app.route('/api/fir/list', methods=['GET'])
@jwt_required()
def get_firs():
    """Get list of all FIRs"""
    conn = get_db_connection()
    if not conn:
        return jsonify({'message': 'Database connection failed'}), 500
    
    try:
        cursor = conn.cursor(dictionary=True)
        
        query = """
            SELECT f.fir_id, f.fir_number, DATE_FORMAT(f.fir_date, '%Y-%m-%d') as fir_date, f.description, f.crime_type_id, ct.crime_name AS crime_type, 
                   f.location_id, cl.location_name AS location,
                   o.officer_name, cs.status
            FROM FIRs f
            JOIN CrimeTypes ct ON f.crime_type_id = ct.crime_type_id
            JOIN CrimeLocations cl ON f.location_id = cl.location_id
            JOIN Officers o ON f.officer_id = o.officer_id
            LEFT JOIN (
                SELECT c1.fir_id, c1.status FROM CaseStatus c1
                INNER JOIN (SELECT fir_id, MAX(case_status_id) as max_id FROM CaseStatus GROUP BY fir_id) c2
                ON c1.case_status_id = c2.max_id
            ) cs ON f.fir_id = cs.fir_id
            ORDER BY f.fir_id DESC
        """
        cursor.execute(query)
        firs = cursor.fetchall()
        
        return jsonify(firs), 200
        
    except Error as err:
        print(f"Error: {err}")
        return jsonify({'message': 'Failed to fetch FIRs'}), 500
    finally:
        cursor.close()
        conn.close()

@app.route('/api/fir/create', methods=['POST'])
@jwt_required()
def create_fir():
    """Create a new FIR"""
    officer_id = get_jwt_identity()
    data = request.get_json()
    
    conn = get_db_connection()
    if not conn:
        return jsonify({'message': 'Database connection failed'}), 500
    
    try:
        cursor = conn.cursor()
        
        # Get officer's station
        cursor.execute("SELECT station_id FROM Officers WHERE officer_id = %s", (officer_id,))
        officer = cursor.fetchone()
        
        if not officer:
            return jsonify({'message': 'Officer not found'}), 404
        
        station_id = officer[0]
        
        # Create FIR
        query = """
            INSERT INTO FIRs (fir_number, fir_date, crime_type_id, location_id, 
                            description, officer_id, station_id)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """
        
        cursor.execute(query, (
            data['fir_number'],
            data['fir_date'],
            data['crime_type_id'],
            data.get('location_id', 1),  # Default location
            data['description'],
            officer_id,
            station_id
        ))
        
        fir_id = cursor.lastrowid
        
        # Create initial case status
        status_query = """
            INSERT INTO CaseStatus (fir_id, status, status_date, updated_by)
            VALUES (%s, 'Filed', CURDATE(), %s)
        """
        cursor.execute(status_query, (fir_id, officer_id))
        
        conn.commit()
        
        return jsonify({
            'message': 'FIR created successfully',
            'fir_id': fir_id
        }), 201
        
    except Error as err:
        conn.rollback()
        print(f"Error: {err}")
        return jsonify({'message': 'Failed to create FIR'}), 500
    finally:
        cursor.close()
        cursor.close()
        conn.close()

@app.route('/api/fir/update/<int:id>', methods=['PUT'])
@jwt_required()
def update_fir(id):
    data = request.get_json()
    conn = get_db_connection()
    if not conn: return jsonify({'message': 'Database connection failed'}), 500
    try:
        cursor = conn.cursor()
        query = """
            UPDATE FIRs SET fir_number=%s, fir_date=%s, crime_type_id=%s, 
                            location_id=%s, description=%s 
            WHERE fir_id=%s
        """
        cursor.execute(query, (
            data['fir_number'], data['fir_date'], data['crime_type_id'],
            data.get('location_id', 1), data['description'], id
        ))
        conn.commit()
        return jsonify({'message': 'FIR updated successfully'}), 200
    except Error as err:
        conn.rollback()
        return jsonify({'message': f'Failed to update FIR: {err}'}), 500
    finally:
        cursor.close()
        conn.close()

@app.route('/api/fir/delete/<int:id>', methods=['DELETE'])
@jwt_required()
def delete_fir(id):
    conn = get_db_connection()
    if not conn: return jsonify({'message': 'Database connection failed'}), 500
    try:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM FIRs WHERE fir_id=%s", (id,))
        conn.commit()
        return jsonify({'message': 'FIR deleted successfully'}), 200
    except Error as err:
        conn.rollback()
        if err.errno == 1451:
            return jsonify({'message': 'Cannot delete FIR; it has associated records.'}), 400
        return jsonify({'message': f'Failed to delete FIR'}), 500
    finally:
        cursor.close()
        conn.close()

# ============ SUSPECT MANAGEMENT ENDPOINTS ============

@app.route('/api/suspect/list', methods=['GET'])
@jwt_required()
def get_suspects():
    """Get list of all suspects"""
    conn = get_db_connection()
    if not conn:
        return jsonify({'message': 'Database connection failed'}), 500
    
    try:
        cursor = conn.cursor(dictionary=True)
        
        query = """
            SELECT suspect_id, first_name, last_name, DATE_FORMAT(date_of_birth, '%Y-%m-%d') as date_of_birth, gender,
                   contact_number, risk_level, status
            FROM Suspects
            ORDER BY suspect_id DESC
        """
        cursor.execute(query)
        suspects = cursor.fetchall()
        
        return jsonify(suspects), 200
        
    except Error as err:
        print(f"Error: {err}")
        return jsonify({'message': 'Failed to fetch suspects'}), 500
    finally:
        cursor.close()
        conn.close()

@app.route('/api/suspect/create', methods=['POST'])
@jwt_required()
def create_suspect():
    """Create a new suspect"""
    data = request.get_json()
    
    conn = get_db_connection()
    if not conn:
        return jsonify({'message': 'Database connection failed'}), 500
    
    try:
        cursor = conn.cursor()
        
        query = """
            INSERT INTO Suspects (first_name, last_name, date_of_birth, gender,
                                contact_number, address, risk_level, status)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """
        
        cursor.execute(query, (
            data['first_name'],
            data['last_name'],
            data['date_of_birth'],
            data['gender'],
            data.get('contact_number'),
            data.get('address'),
            data.get('risk_level', 'Medium'),
            data.get('status', 'Wanted')
        ))
        
        conn.commit()
        
        return jsonify({'message': 'Suspect created successfully'}), 201
        
    except Error as err:
        conn.rollback()
        print(f"Error: {err}")
        return jsonify({'message': 'Failed to create suspect'}), 500
    finally:
        cursor.close()
        cursor.close()
        conn.close()

@app.route('/api/suspect/update/<int:id>', methods=['PUT'])
@jwt_required()
def update_suspect(id):
    data = request.get_json()
    conn = get_db_connection()
    if not conn: return jsonify({'message': 'Database connection failed'}), 500
    try:
        cursor = conn.cursor()
        query = """
            UPDATE Suspects SET first_name=%s, last_name=%s, date_of_birth=%s, gender=%s,
                                contact_number=%s, risk_level=%s, status=%s 
            WHERE suspect_id=%s
        """
        cursor.execute(query, (
            data['first_name'], data['last_name'], data['date_of_birth'], data['gender'],
            data.get('contact_number'), data.get('risk_level', 'Medium'), data.get('status', 'Wanted'), id
        ))
        conn.commit()
        return jsonify({'message': 'Suspect updated successfully'}), 200
    except Error as err:
        conn.rollback()
        return jsonify({'message': f'Failed to update suspect: {err}'}), 500
    finally:
        cursor.close()
        conn.close()

@app.route('/api/suspect/delete/<int:id>', methods=['DELETE'])
@jwt_required()
def delete_suspect(id):
    conn = get_db_connection()
    if not conn: return jsonify({'message': 'Database connection failed'}), 500
    try:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM Suspects WHERE suspect_id=%s", (id,))
        conn.commit()
        return jsonify({'message': 'Suspect deleted successfully'}), 200
    except Error as err:
        conn.rollback()
        if err.errno == 1451:
            return jsonify({'message': 'Cannot delete suspect; active FIRs present.'}), 400
        return jsonify({'message': f'Failed to delete suspect'}), 500
    finally:
        cursor.close()
        conn.close()

# ============ VICTIM MANAGEMENT ENDPOINTS ============

@app.route('/api/victim/list', methods=['GET'])
@jwt_required()
def get_victims():
    """Get list of all victims"""
    conn = get_db_connection()
    if not conn:
        return jsonify({'message': 'Database connection failed'}), 500
    
    try:
        cursor = conn.cursor(dictionary=True)
        
        query = """
            SELECT victim_id, first_name, last_name, DATE_FORMAT(date_of_birth, '%Y-%m-%d') as date_of_birth, gender,
                   contact_number, status
            FROM Victims
            ORDER BY victim_id DESC
        """
        cursor.execute(query)
        victims = cursor.fetchall()
        
        return jsonify(victims), 200
        
    except Error as err:
        print(f"Error: {err}")
        return jsonify({'message': 'Failed to fetch victims'}), 500
    finally:
        cursor.close()
        conn.close()

@app.route('/api/victim/create', methods=['POST'])
@jwt_required()
def create_victim():
    """Create a new victim"""
    data = request.get_json()
    
    conn = get_db_connection()
    if not conn:
        return jsonify({'message': 'Database connection failed'}), 500
    
    try:
        cursor = conn.cursor()
        
        query = """
            INSERT INTO Victims (first_name, last_name, date_of_birth, gender,
                               contact_number, address, status)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """
        
        cursor.execute(query, (
            data['first_name'],
            data['last_name'],
            data['date_of_birth'],
            data['gender'],
            data.get('contact_number'),
            data.get('address'),
            data.get('status', 'Active')
        ))
        
        conn.commit()
        
        return jsonify({'message': 'Victim created successfully'}), 201
        
    except Error as err:
        conn.rollback()
        print(f"Error: {err}")
        return jsonify({'message': 'Failed to create victim'}), 500
    finally:
        cursor.close()
        cursor.close()
        conn.close()

@app.route('/api/victim/update/<int:id>', methods=['PUT'])
@jwt_required()
def update_victim(id):
    data = request.get_json()
    conn = get_db_connection()
    if not conn: return jsonify({'message': 'Database connection failed'}), 500
    try:
        cursor = conn.cursor()
        query = """
            UPDATE Victims SET first_name=%s, last_name=%s, date_of_birth=%s, gender=%s,
                               contact_number=%s, address=%s 
            WHERE victim_id=%s
        """
        cursor.execute(query, (
            data['first_name'], data['last_name'], data['date_of_birth'], data['gender'],
            data.get('contact_number'), data.get('address'), id
        ))
        conn.commit()
        return jsonify({'message': 'Victim updated successfully'}), 200
    except Error as err:
        conn.rollback()
        return jsonify({'message': f'Failed to update victim: {err}'}), 500
    finally:
        cursor.close()
        conn.close()

@app.route('/api/victim/delete/<int:id>', methods=['DELETE'])
@jwt_required()
def delete_victim(id):
    conn = get_db_connection()
    if not conn: return jsonify({'message': 'Database connection failed'}), 500
    try:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM Victims WHERE victim_id=%s", (id,))
        conn.commit()
        return jsonify({'message': 'Victim deleted successfully'}), 200
    except Error as err:
        conn.rollback()
        if err.errno == 1451:
            return jsonify({'message': 'Cannot delete victim; attached to FIR.'}), 400
        return jsonify({'message': f'Failed to delete victim'}), 500
    finally:
        cursor.close()
        conn.close()

# ============ OFFICER MANAGEMENT ENDPOINTS ============

@app.route('/api/officer/list', methods=['GET'])
@jwt_required()
def get_officers():
    """Get list of all officers"""
    conn = get_db_connection()
    if not conn:
        return jsonify({'message': 'Database connection failed'}), 500
    
    try:
        cursor = conn.cursor(dictionary=True)
        
        query = """
            SELECT o.officer_id, o.officer_name, o.badge_number, o.rank, o.role,
                   ps.station_name, o.status, o.contact_number
            FROM Officers o
            JOIN PoliceStations ps ON o.station_id = ps.station_id
            ORDER BY o.officer_id DESC
        """
        cursor.execute(query)
        officers = cursor.fetchall()
        
        return jsonify(officers), 200
        
    except Error as err:
        print(f"Error: {err}")
        return jsonify({'message': 'Failed to fetch officers'}), 500
    finally:
        cursor.close()
        conn.close()

@app.route('/api/officer/create', methods=['POST'])
@jwt_required()
def create_officer():
    """Create a new officer"""
    data = request.get_json()
    
    conn = get_db_connection()
    if not conn:
        return jsonify({'message': 'Database connection failed'}), 500
    
    try:
        cursor = conn.cursor()
        
        query = """
            INSERT INTO Officers (officer_name, badge_number, `rank`, role,
                                station_id, status)
            VALUES (%s, %s, %s, %s, %s, %s)
        """
        
        cursor.execute(query, (
            data['officer_name'],
            data['badge_number'],
            data.get('rank', 'Officer'),
            data.get('role', 'Officer'),
            data['station_id'],
            data.get('status', 'Active')
        ))
        
        conn.commit()
        
        return jsonify({'message': 'Officer created successfully'}), 201
        
    except Error as err:
        conn.rollback()
        print(f"Error: {err}")
        return jsonify({'message': 'Failed to create officer'}), 500
    finally:
        cursor.close()
        cursor.close()
        conn.close()

@app.route('/api/officer/update/<int:id>', methods=['PUT'])
@jwt_required()
def update_officer(id):
    data = request.get_json()
    conn = get_db_connection()
    if not conn: return jsonify({'message': 'Database connection failed'}), 500
    try:
        cursor = conn.cursor()
        query = """
            UPDATE Officers SET officer_name=%s, badge_number=%s, `rank`=%s, role=%s,
                                station_id=%s 
            WHERE officer_id=%s
        """
        cursor.execute(query, (
            data['officer_name'], data['badge_number'], data.get('rank', 'Officer'),
            data.get('role', 'Officer'), data['station_id'], id
        ))
        conn.commit()
        return jsonify({'message': 'Officer updated successfully'}), 200
    except Error as err:
        conn.rollback()
        return jsonify({'message': f'Failed to update officer: {err}'}), 500
    finally:
        cursor.close()
        conn.close()

@app.route('/api/officer/delete/<int:id>', methods=['DELETE'])
@jwt_required()
def delete_officer(id):
    conn = get_db_connection()
    if not conn: return jsonify({'message': 'Database connection failed'}), 500
    try:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM Officers WHERE officer_id=%s", (id,))
        conn.commit()
        return jsonify({'message': 'Officer deleted successfully'}), 200
    except Error as err:
        conn.rollback()
        if err.errno == 1451:
            return jsonify({'message': 'Cannot delete officer; they have associated case records.'}), 400
        return jsonify({'message': f'Failed to delete officer'}), 500
    finally:
        cursor.close()
        conn.close()

# ============ CASE STATUS ENDPOINTS ============

@app.route('/api/case-status/list', methods=['GET'])
@jwt_required()
def get_case_status():
    """Get case status list"""
    conn = get_db_connection()
    if not conn:
        return jsonify({'message': 'Database connection failed'}), 500
    
    try:
        cursor = conn.cursor(dictionary=True)
        
        query = """
            SELECT cs.case_status_id, f.fir_id, f.fir_number, ct.crime_name AS crime_type, cs.status,
                   DATE_FORMAT(cs.status_date, '%Y-%m-%d') as status_date, o.officer_name AS updated_by
            FROM CaseStatus cs
            JOIN FIRs f ON cs.fir_id = f.fir_id
            JOIN CrimeTypes ct ON f.crime_type_id = ct.crime_type_id
            JOIN Officers o ON cs.updated_by = o.officer_id
            ORDER BY cs.status_date DESC
        """
        cursor.execute(query)
        case_statuses = cursor.fetchall()
        
        return jsonify(case_statuses), 200
        
    except Error as err:
        print(f"Error: {err}")
        return jsonify({'message': 'Failed to fetch case statuses'}), 500
    finally:
        cursor.close()
        conn.close()

@app.route('/api/case-status/update/<int:fir_id>', methods=['POST'])
@jwt_required()
def update_case_status(fir_id):
    """Update case status for an FIR by inserting a new record"""
    officer_id = get_jwt_identity()
    data = request.get_json()
    
    conn = get_db_connection()
    if not conn:
        return jsonify({'message': 'Database connection failed'}), 500
        
    try:
        cursor = conn.cursor()
        
        # Verify FIR exists
        cursor.execute("SELECT fir_id FROM FIRs WHERE fir_id = %s", (fir_id,))
        if not cursor.fetchone():
            return jsonify({'message': 'FIR not found'}), 404
            
        status = data.get('status')
        notes = data.get('notes', '')
        
        if not status:
            return jsonify({'message': 'Status is required'}), 400
            
        # Valid statuses match the ENUM in the database
        valid_statuses = ['Filed', 'Under Investigation', 'Surveillance', 'Arrest Warrant Issued', 
                         'Arrested', 'Charge Sheet Filed', 'Court Trial', 'Closed', 'Acquitted']
                         
        if status not in valid_statuses:
            return jsonify({'message': 'Invalid status provided'}), 400
            
        query = """
            INSERT INTO CaseStatus (fir_id, status, status_date, notes, updated_by)
            VALUES (%s, %s, CURDATE(), %s, %s)
        """
        
        cursor.execute(query, (fir_id, status, notes, officer_id))
        conn.commit()
        
        return jsonify({'message': 'Case status updated successfully'}), 201
        
    except Error as err:
        conn.rollback()
        print(f"Error updating case status: {err}")
        return jsonify({'message': 'Failed to update case status'}), 500
    finally:
        cursor.close()
        conn.close()

# ============ ANALYTICS ENDPOINTS ============

@app.route('/api/analytics/crime-distribution', methods=['GET'])
@jwt_required()
def get_crime_distribution():
    """Get crime distribution data"""
    return jsonify({
        'distribution': [
            {'category': 'Theft', 'count': 15},
            {'category': 'Assault', 'count': 8},
            {'category': 'Burglary', 'count': 12}
        ]
    }), 200

@app.route('/api/prediction/run', methods=['POST'])
@jwt_required()
def run_prediction():
    """Run crime prediction analysis"""
    # This will call the analytics module
    # For now, return mock data
    
    return jsonify({
        'high_risk_locations': ['Downtown', 'Industrial Area', 'Market District'],
        'peak_hours': ['20:00-22:00', '14:00-16:00'],
        'predicted_rate': '85'
    }), 200

# ============ ERROR HANDLERS ============

@app.errorhandler(404)
def not_found(error):
    return jsonify({'message': 'Resource not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'message': 'Internal server error'}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
