from flask import Blueprint, request, jsonify
from blueprints.auth import token_required, role_required
from data_store import get_dashboard_data
from ai_service import parse_resume_with_gemini

student_bp = Blueprint('student', __name__, url_prefix='/student')

@student_bp.route('/dashboard', methods=['GET'])
@role_required('Student') # Workflow Step 5 & 6: Requires 'Student' role
def student_dashboard():
    """Retrieves data for the Student dashboard."""
    user_info = request.user_info # Access user info from the JWT payload
    
    data = get_dashboard_data(user_info['role'])

    return jsonify({
        "message": f"Welcome back, Student {user_info['email']}! Drives fetched successfully.",
        "drives": data.get('drives', [])
    }), 200

@student_bp.route('/upload_resume', methods=['POST'])
@role_required('Student') # Workflow Step 7: Requires 'Student' role
def upload_resume():
    """
    Handles resume upload and triggers Gemini AI structured data extraction.
    Workflow Step 7: Backend logic for AI integration.
    """
    data = request.get_json()
    resume_file_content = data.get('resume_file', '')
    
    if not resume_file_content:
        return jsonify({"message": "No resume file content provided."}), 400

    # Call the AI Service (Simulated Gemini Call)
    try:
        parsed_json_string = parse_resume_with_gemini(resume_file_content)
        
        return jsonify({
            "message": "Resume uploaded successfully and AI parsing complete.",
            "parsed_data": parsed_json_string
        }), 200
    except Exception as e:
        return jsonify({"message": f"AI Parsing failed: {e}"}), 500