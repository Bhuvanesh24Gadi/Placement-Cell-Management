from flask import Blueprint, request, jsonify
from blueprints.auth import role_required
from data_store import get_pending_approvals, get_dashboard_data

hod_bp = Blueprint('hod', __name__, url_prefix='/hod')

@hod_bp.route('/approvals/pending', methods=['GET'])
@role_required('HOD') # Workflow Step 6: Requires 'HOD' role
def get_pending_approvals_list():
    """Retrieves a list of students pending HOD approval."""
    approvals = get_pending_approvals()

    return jsonify({
        "message": "Pending approvals fetched successfully.",
        "students": approvals
    }), 200

@hod_bp.route('/approvals/<student_id>', methods=['POST'])
@role_required('HOD') # Workflow Step 6: Requires 'HOD' role
def handle_approval(student_id):
    """Simulates approving or rejecting a student's profile."""
    data = request.get_json()
    action = data.get('action') # 'approve' or 'reject'

    if action not in ['approve', 'reject']:
        return jsonify({"message": "Invalid action specified."}), 400
    
    # In a real app, this would update the student's status in the database
    
    return jsonify({
        "message": f"Student {student_id} successfully marked as {action}d."
    }), 200

@hod_bp.route('/reports/performance', methods=['GET'])
@role_required('HOD') # Workflow Step 6: Requires 'HOD' role
def view_performance_report():
    """Retrieves Department performance report data."""
    data = get_dashboard_data('HOD')

    return jsonify({
        "message": "Department performance report fetched successfully.",
        "report": data.get('report', {})
    }), 200