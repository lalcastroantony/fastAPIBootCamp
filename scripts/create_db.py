import psycopg2
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT
from dotenv import load_dotenv
import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

load_dotenv()

def create_database():
    database_url = os.getenv("DATABASE_URL")
    
    # Parse the connection string to get individual components
    # Example: postgresql://username:password@localhost:5432/fastapi_db
    if database_url.startswith("postgresql://"):
        parts = database_url.replace("postgresql://", "").split("/")
        db_name = parts[-1]  # fastapi_db
        connection_parts = parts[0].split("@")
        user_pass = connection_parts[0].split(":")
        host_port = connection_parts[1].split(":")
        
        username = user_pass[0]
        password = user_pass[1] if len(user_pass) > 1 else ""
        host = host_port[0]
        port = host_port[1] if len(host_port) > 1 else "5432"
        
        try:
            # Connect to PostgreSQL server (without specifying database)
            conn = psycopg2.connect(
                host=host,
                port=port,
                user=username,
                password=password
            )
            conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
            
            cursor = conn.cursor()
            
            # Check if database exists
            cursor.execute(f"SELECT 1 FROM pg_database WHERE datname = '{db_name}'")
            exists = cursor.fetchone()
            
            if not exists:
                cursor.execute(f'CREATE DATABASE "{db_name}"')
                print(f"Database '{db_name}' created successfully!")
            else:
                print(f"Database '{db_name}' already exists.")
                
            cursor.close()
            conn.close()
            
        except psycopg2.Error as e:
            print(f"Error creating database: {e}")
            print("Please make sure PostgreSQL is running and credentials are correct.")
            
    else:
        print("This script is for PostgreSQL databases only.")

if __name__ == "__main__":
    create_database()