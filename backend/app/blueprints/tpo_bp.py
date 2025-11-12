from flask import Blueprint, request, jsonify
from blueprints.auth import role_required
from data_store import add_drive, get_dashboard_data

tpo_bp = Blueprint('tpo', __name__, url_prefix='/tpo')

@tpo_bp.route('/drives', methods=['POST'])
@role_required('TPO') # Workflow Step 6: Requires 'TPO' role
def create_drive():
    """Creates a new placement drive."""
    data = request.get_json()
    drive_name = data.get('name')
    details = data.get('details', 'No details provided')

    if not drive_name:
        return jsonify({"message": "Drive name is required"}), 400

    new_drive_name = add_drive(drive_name, details)
    
    return jsonify({
        "message": "Placement drive created successfully.",
        "drive_name": new_drive_name
    }), 201

@tpo_bp.route('/reports', methods=['GET'])
@role_required('TPO') # Workflow Step 6: Requires 'TPO' role
def view_reports():
    """Retrieves TPO reports and statistics (including AI filter data)."""
    data = get_dashboard_data('TPO')

    return jsonify({
        "message": "TPO reports fetched successfully.",
        "stats": data.get('stats', {})
    }), 200