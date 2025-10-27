# config.py

DRIVER = 'ODBC Driver 17 for SQL Server'
SERVER = 'localhost\\SQLEXPRESS'
DATABASE = 'ATMPuebla'
USERNAME = 'sa'
PASSWORD = 'jcanul719'

SQLALCHEMY_DATABASE_URI = (
    f'mssql+pyodbc://{USERNAME}:{PASSWORD}@{SERVER}/{DATABASE}?driver={DRIVER.replace(" ", "+")}'
)

SQLALCHEMY_TRACK_MODIFICATIONS = False
