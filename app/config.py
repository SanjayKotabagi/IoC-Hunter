import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'dev-fallback-key')
    SQLALCHEMY_DATABASE_URI = os.environ.get('SQLALCHEMY_DATABASE_URI', 'sqlite:///ioc_hunter.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    REDIS_URL = os.environ.get('REDIS_URL', 'redis://localhost:6379/0')
    
    # Celery Configuration
    CELERY_BROKER_URL = REDIS_URL
    CELERY_RESULT_BACKEND = REDIS_URL
    
    # Groq AI
    GROQ_API_KEY = os.environ.get('GROQ_API_KEY')
    GROQ_MODEL = os.environ.get('GROQ_MODEL', 'llama3-70b-8192')
    
    # SIEM Configs
    MOCK_SIEM = os.environ.get('MOCK_SIEM', 'True').lower() in ['true', '1', 'yes']
    SPLUNK_HOST = os.environ.get('SPLUNK_HOST')
    SPLUNK_USERNAME = os.environ.get('SPLUNK_USERNAME')
    SPLUNK_PASSWORD = os.environ.get('SPLUNK_PASSWORD')
    
    # API Keys
    ABUSEIPDB_API_KEY = os.environ.get('ABUSEIPDB_API_KEY')
    ALIENVAULT_API_KEY = os.environ.get('ALIENVAULT_API_KEY')
