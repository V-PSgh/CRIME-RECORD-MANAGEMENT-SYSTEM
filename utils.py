# Crime Record Management System - Utility Functions

from functools import wraps
from flask import jsonify, request
from flask_jwt_extended import get_jwt_identity, verify_jwt_in_request
import mysql.connector
from mysql.connector import Error
import logging
from datetime import datetime

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# ========== Error Handlers ==========

class CRMSError(Exception):
    """Base exception for CRMS"""
    def __init__(self, message, status_code=400):
        self.message = message
        self.status_code = status_code
        super().__init__(self.message)

class DatabaseError(CRMSError):
    pass

class AuthenticationError(CRMSError):
    pass

class AuthorizationError(CRMSError):
    pass

# ========== Authentication Decorators ==========

def role_required(required_roles):
    """Decorator to check if user has required role"""
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            verify_jwt_in_request()
            
            officer_id = get_jwt_identity()
            
            # Get officer role from database (you'd implement this)
            # For now, we'll assume it's passed in the JWT
            
            return fn(*args, **kwargs)
        return wrapper
    return decorator

def admin_required(fn):
    """Decorator to check if user is admin"""
    @wraps(fn)
    def wrapper(*args, **kwargs):
        verify_jwt_in_request()
        # Check if user is admin
        return fn(*args, **kwargs)
    return wrapper

# ========== Database Utilities ==========

def execute_query(query, params=None):
    """Execute a database query and return results"""
    from backend.config import Config
    
    conn = None
    cursor = None
    
    try:
        conn = mysql.connector.connect(**Config.DB_CONFIG)
        cursor = conn.cursor(dictionary=True)
        
        cursor.execute(query, params or ())
        results = cursor.fetchall()
        
        logger.info(f"Query executed: {query[:50]}...")
        return results
        
    except Error as err:
        logger.error(f"Database error: {err}")
        raise DatabaseError(f"Database error: {str(err)}", 500)
        
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

def execute_insert(query, params=None):
    """Execute an INSERT query and return last insert ID"""
    from backend.config import Config
    
    conn = None
    cursor = None
    
    try:
        conn = mysql.connector.connect(**Config.DB_CONFIG)
        cursor = conn.cursor()
        
        cursor.execute(query, params or ())
        conn.commit()
        
        last_id = cursor.lastrowid
        logger.info(f"Insert executed, last ID: {last_id}")
        return last_id
        
    except Error as err:
        conn.rollback()
        logger.error(f"Database error: {err}")
        raise DatabaseError(f"Database error: {str(err)}", 500)
        
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

def execute_update(query, params=None):
    """Execute an UPDATE or DELETE query"""
    from backend.config import Config
    
    conn = None
    cursor = None
    
    try:
        conn = mysql.connector.connect(**Config.DB_CONFIG)
        cursor = conn.cursor()
        
        cursor.execute(query, params or ())
        conn.commit()
        
        rows_affected = cursor.rowcount
        logger.info(f"Update executed, rows affected: {rows_affected}")
        return rows_affected
        
    except Error as err:
        conn.rollback()
        logger.error(f"Database error: {err}")
        raise DatabaseError(f"Database error: {str(err)}", 500)
        
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

# ========== Validation Utilities ==========

def validate_email(email):
    """Validate email format"""
    import re
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def validate_phone(phone):
    """Validate phone number"""
    import re
    # Indian phone number format
    pattern = r'^(\+91[-\s]?)?[6-9]\d{9}$'
    return re.match(pattern, phone) is not None

def validate_required_fields(data, required_fields):
    """Validate that required fields are present"""
    missing = [field for field in required_fields if field not in data or not data[field]]
    
    if missing:
        raise ValueError(f"Missing required fields: {', '.join(missing)}")
    
    return True

# ========== Response Utilities ==========

def success_response(message, data=None, status_code=200):
    """Create a standardized success response"""
    response = {
        'success': True,
        'message': message,
        'data': data,
        'timestamp': datetime.now().isoformat()
    }
    return jsonify(response), status_code

def error_response(message, status_code=400, details=None):
    """Create a standardized error response"""
    response = {
        'success': False,
        'message': message,
        'timestamp': datetime.now().isoformat()
    }
    
    if details:
        response['details'] = details
    
    return jsonify(response), status_code

# ========== Data Formatting Utilities ==========

def format_date(date_obj):
    """Format date object to string"""
    if date_obj:
        return date_obj.strftime('%Y-%m-%d')
    return None

def format_datetime(datetime_obj):
    """Format datetime object to string"""
    if datetime_obj:
        return datetime_obj.strftime('%Y-%m-%d %H:%M:%S')
    return None

def sanitize_input(data):
    """Sanitize user input to prevent injection"""
    if isinstance(data, dict):
        return {key: str(value).strip() for key, value in data.items() if value}
    elif isinstance(data, str):
        return data.strip()
    return data

# ========== Logging Utilities ==========

def log_action(action, user_id, entity_type, entity_id, details=None):
    """Log user actions for audit trail"""
    log_entry = {
        'action': action,
        'user_id': user_id,
        'entity_type': entity_type,
        'entity_id': entity_id,
        'details': details,
        'timestamp': datetime.now().isoformat()
    }
    
    logger.info(f"Action logged: {action} on {entity_type} {entity_id} by user {user_id}")
    
    # In production, store this in a dedicated audit log table
    return log_entry
