from flask import request, jsonify, current_app
from functools import wraps
import jwt

def token_required(f):
    """Checks for a valid JWT in the Authorization header (Workflow Step 5)."""
    @wraps(f)
    def decorated(*args, **kwargs):
        token = None
        if 'Authorization' in request.headers:
            auth_header = request.headers['Authorization']
            if auth_header.startswith('Bearer '):
                token = auth_header.split(' ')[1]

        if not token:
            return jsonify({'message': 'Authorization token is missing!'}), 401
        
        try:
            # Use SECRET_KEY from current app configuration
            secret = current_app.config['SECRET_KEY']
            data = jwt.decode(token, secret, algorithms=["HS256"])
            # Attach user info to the request object
            request.user_info = data 
        except jwt.ExpiredSignatureError:
            return jsonify({'message': 'Token has expired'}), 401
        except jwt.InvalidTokenError:
            return jsonify({'message': 'Token is invalid'}), 401
        except Exception:
             return jsonify({'message': 'Server error decoding token'}), 500

        return f(*args, **kwargs)
    return decorated

def role_required(required_role):
    """Ensures the authenticated user has the specified role (Workflow Step 6)."""
    def decorator(f):
        @wraps(f)
        @token_required # Ensure token validation runs first
        def wrapper(*args, **kwargs):
            user_role = request.user_info.get('role')
            
            # Workflow Step 6: Core Role Check
            if user_role != required_role:
                # Optional: Allow TPO to view HOD screens for demo flexibility
                if required_role == 'HOD' and user_role == 'TPO':
                    pass
                else:
                    return jsonify({'message': f'Access forbidden: Role must be {required_role}'}), 403
            
            return f(*args, **kwargs)
        return wrapper
    return decorator