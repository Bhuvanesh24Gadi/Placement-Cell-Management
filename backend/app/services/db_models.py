# Mock data store for demonstration purposes.
# In a production app, this would be DB access code (e.g., SQLAlchemy/Firestore).

# Hardcoded User Credentials (Password: 'pass')
MOCK_USERS = {
    "student@college.edu": {"password": "pass", "role": "Student", "name": "Alice Student", "id": "S101"},
    "tpo@college.edu": {"password": "pass", "role": "TPO", "name": "Bob TPO", "id": "T201"},
    "hod@college.edu": {"password": "pass", "role": "HOD", "name": "Carol HOD", "id": "H301"},
}

MOCK_DRIVES = [
    "TechCorp 2025 (Deadline: 15 Dec)",
    "Innovate Solutions Internship (Open)",
    "Global Finance Analyst Role",
]

MOCK_PENDING_APPROVALS = [
    {"id": "S102", "name": "David Candidate", "email": "david@college.edu", "details": "High GPA, pending HOD approval."},
    {"id": "S103", "name": "Eve Candidate", "email": "eve@college.edu", "details": "Needs document verification."},
]

MOCK_REPORTS = {
    "TPO": {
        "total_applications": 550,
        "ai_filtered": 420,
        "top_skills": ["Python", "Cloud Computing", "Data Science"],
    },
    "HOD": {
        "department": "Computer Science",
        "gpa_avg": 8.7,
        "placed_percentage": 92.5,
        "top_skills_needed": ["DevOps", "Cybersecurity", "Embedded Systems"],
    }
}

def get_user_by_email(email):
    """Retrieves user data for login validation."""
    return MOCK_USERS.get(email)

def get_pending_approvals():
    """Retrieves list of students needing HOD approval."""
    return list(MOCK_PENDING_APPROVALS)

def add_drive(name, details):
    """Simulates adding a new drive."""
    MOCK_DRIVES.append(f"{name} (Details: {details})")
    return name

def get_dashboard_data(role):
    """Retrieves role-specific data."""
    if role == "Student":
        return {"drives": list(MOCK_DRIVES)}
    if role == "TPO":
        return {"stats": MOCK_REPORTS["TPO"]}
    if role == "HOD":
        return {"report": MOCK_REPORTS["HOD"]}
    return {}

def update_approval_status(student_id, action):
    """Simulates updating approval status by removing from pending list."""
    global MOCK_PENDING_APPROVALS
    MOCK_PENDING_APPROVALS = [
        s for s in MOCK_PENDING_APPROVALS if s['id'] != student_id
    ]
    return f"Student {student_id} marked as {action}d in mock DB."