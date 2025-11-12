import os

class Config:
    # IMPORTANT: The SECRET_KEY is used for JWT encoding/decoding. 
    # Must be kept secret and should be loaded from an environment variable in production.
    SECRET_KEY = os.getenv('SECRET_KEY', 'a_strong_default_secret_key_for_development')
    
    # Flask Environment settings
    FLASK_ENV = os.getenv('FLASK_ENV', 'development') 
    
    # Add other configuration like database connection strings here