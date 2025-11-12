from flask import Blueprint, request, jsonify
from functools import wraps
from datetime import datetime, timedelta, timezone
import jwt
from data_store import get_user_by_email

# NOTE: SECRET_KEY should be loaded from app.config in a real app.
SECRET_KEY = "your_super_secret_key_12345"

auth_bp = Blueprint('auth', __name__, url_prefix='/auth')

@auth_bp.route('/login', methods=['POST'])
def login():
    """
    Handles user login and JWT generation.
    Workflow Step 1 (Request), Step 2 (Validation), Step 3 (JWT Generation).
    """
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')

    if not email or not password:
        return jsonify({"message": "Missing email or password"}), 400

    user = get_user_by_email(email)

    # Workflow Step 2: Mock backend validation (Password check)
    if not user or user['password'] != password:
        return jsonify({"message": "Invalid credentials"}), 401

    # Workflow Step 3: JWT Generation
    try:
        expiration = datetime.now(timezone.utc) + timedelta(hours=24)
        payload = {
            'user_id': user['id'],
            'email': email,
            'role': user['role'],  # Important: embedding the role
            'exp': expiration
        }
        token = jwt.encode(payload, SECRET_KEY, algorithm="HS256")
        
        return jsonify({
            "message": "Login successful",
            "token": token,
            "role": user['role']
        }), 200
    except Exception as e:
        print(f"JWT encoding error: {e}")
        return jsonify({"message": "Could not generate token"}), 500

# JWT Token Verification Decorator (Used by other blueprints)
def token_required(f):
    """Checks for a valid JWT in the Authorization header."""
    @wraps(f)
    def decorated(*args, **kwargs):
        token = None
        if 'Authorization' in request.headers:
            # Expecting "Bearer <token>"
            auth_header = request.headers['Authorization']
            if auth_header.startswith('Bearer '):
                token = auth_header.split(' ')[1]

        if not token:
            return jsonify({'message': 'Token is missing or invalid!'}), 401
        
        try:
            # Decode the token and extract payload
            data = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
            # Pass the decoded payload (containing user info/role) to the wrapped function
            request.user_info = data 
        except jwt.ExpiredSignatureError:
            return jsonify({'message': 'Token has expired'}), 401
        except jwt.InvalidTokenError:
            return jsonify({'message': 'Token is invalid'}), 401

        return f(*args, **kwargs)
    return decorated

# Role-Based Access Control Decorator (Workflow Step 6)
def role_required(required_role):
    """Ensures the authenticated user has the specified role."""
    def decorator(f):
        @wraps(f)
        @token_required # Ensure token is checked first
        def wrapper(*args, **kwargs):
            # request.user_info is set by token_required
            user_role = request.user_info.get('role')
            
            # Allow TPO access to HOD routes for demo purposes (optional)
            if required_role == 'HOD' and user_role == 'TPO':
                 return f(*args, **kwargs)

            # Workflow Step 6: Role Check
            if user_role != required_role:
                return jsonify({'message': f'Access forbidden: Role must be {required_role}'}), 403
            return f(*args, **kwargs)
        return wrapper
    return decorator