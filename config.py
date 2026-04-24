import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'lms-secret-key-2024'
    # MySQL connection string – override via environment variable in production:
    # mysql+pymysql://user:password@host/dbname
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
        'sqlite:///library.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
