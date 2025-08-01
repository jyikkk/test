import os

class Config:
    SECRET_KEY = os.getenv('SECRET_KEY', 'devkey')
    # Update the following line with your actual password, URL-encoded if it contains special characters
    SQLALCHEMY_DATABASE_URI = os.getenv(
        'DATABASE_URL',
        'mysql+pymysql://422636_group5:T9w%23zP3q%40L%21m8VxB2e%5EK@mysql-librarydcpegroup5.alwaysdata.net/librarydcpegroup5_db'
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
