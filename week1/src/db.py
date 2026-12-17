
import os
import psycopg
from dotenv import load_dotenv

# Load .env from the project root
load_dotenv(dotenv_path=".env", override=True)

# Read database configuration
connection = psycopg.connect(
    host=os.getenv("DB_HOST"),
    port=os.getenv("DB_PORT"),
    dbname=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD")
)

print("Successfully connected to PostgreSQL!")

connection.close()
    