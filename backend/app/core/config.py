"""
Application configuration
"""

import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    """Application settings"""
    
    # Application
    APP_NAME: str = os.getenv('APP_NAME', 'GQVL Contract System')
    APP_VERSION: str = os.getenv('APP_VERSION', '1.0.0')
    DEBUG: bool = os.getenv('DEBUG', 'True').lower() == 'true'
    
    # Database
    DATABASE_URL: str = os.getenv('DATABASE_URL')
    
    # JWT
    SECRET_KEY: str = os.getenv('SECRET_KEY')
    ALGORITHM: str = os.getenv('ALGORITHM', 'HS256')
    ACCESS_TOKEN_EXPIRE_MINUTES: int = int(os.getenv('ACCESS_TOKEN_EXPIRE_MINUTES', 30))
    
    # Google Cloud
    GOOGLE_APPLICATION_CREDENTIALS: str = os.getenv('GOOGLE_APPLICATION_CREDENTIALS')
    GOOGLE_DOCS_TEMPLATE_ID: str = os.getenv('GOOGLE_DOCS_TEMPLATE_ID')
    GOOGLE_DRIVE_FOLDER_ID: str = os.getenv('GOOGLE_DRIVE_FOLDER_ID', '')

    # Google Cloud Storage
    GOOGLE_CLOUD_PROJECT_ID: str = os.getenv('GOOGLE_CLOUD_PROJECT_ID')
    GCS_BUCKET_NAME: str = os.getenv('GCS_BUCKET_NAME')
    GOOGLE_SERVICE_ACCOUNT_FILE: str = os.getenv('GOOGLE_SERVICE_ACCOUNT_FILE', 'service-account-key.json')
    
    # CORS
    ALLOWED_ORIGINS: list = os.getenv('ALLOWED_ORIGINS', 'http://localhost:3000,http://localhost:5173').split(',')
    
    # Business Rules
    ANNUAL_INTEREST_RATE: float = float(os.getenv('ANNUAL_INTEREST_RATE', 0.079248))
    MAX_LOAN_AMOUNT: int = int(os.getenv('MAX_LOAN_AMOUNT', 200000000))
    MAX_LOAN_TERM_MONTHS: int = int(os.getenv('MAX_LOAN_TERM_MONTHS', 120))
    
    # Google API Scopes
    GOOGLE_SCOPES = [
        'https://www.googleapis.com/auth/documents',
        'https://www.googleapis.com/auth/drive'
    ]


# Create settings instance
settings = Settings()

