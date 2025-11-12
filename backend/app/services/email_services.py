# In a real application, this would use a library like smtplib or SendGrid
import time

def send_email(to_address: str, subject: str, body: str):
    """
    Simulates sending an email notification.
    This would be called after certain events, e.g., HOD approval or
    a TPO creating a new drive.
    """
    print("--- SIMULATING EMAIL SERVICE ---")
    print(f"To: {to_address}")
    print(f"Subject: {subject}")
    print(f"Body: {body}")
    # Simulate the time it takes to send an email
    time.sleep(0.5) 
    print("--- EMAIL SENT (MOCK) ---")
    return True