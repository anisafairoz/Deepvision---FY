import mysql.connector
from mysql.connector import errorcode
import os

# Default configuration matches what is in config.py
# You can change these if your local MySQL has different credentials
DB_USER = 'root'
DB_PASSWORD = 'password' # Change this to your real MySQL root password
DB_HOST = 'localhost'
DB_NAME = 'deepvision_db'

def create_database():
    try:
        # Connect to MySQL Server (not the specific DB yet)
        cnx = mysql.connector.connect(
            user=DB_USER,
            password=DB_PASSWORD,
            host=DB_HOST
        )
        cursor = cnx.cursor()
        
        print(f"Connecting to MySQL at {DB_HOST}...")
        
        try:
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DB_NAME} DEFAULT CHARACTER SET 'utf8'")
            print(f"SUCCESS: Database '{DB_NAME}' created (or already exists).")
        except mysql.connector.Error as err:
            print(f"Failed creating database: {err}")
            exit(1)
            
        cursor.close()
        cnx.close()
        
    except mysql.connector.Error as err:
        if err.errno == errorcode.ER_ACCESS_DENIED_ERROR:
            print("ERROR: Invalid User or Password.")
            print(f"Current settings -> User: {DB_USER}, Password: {DB_PASSWORD}")
            print("Please edit 'backend/setup_db_script.py' and 'backend/config.py' with your correct MySQL password.")
        else:
            print(f"ERROR: Could not connect to MySQL. Is the server running? ({err})")
        exit(1)

if __name__ == "__main__":
    create_database()
