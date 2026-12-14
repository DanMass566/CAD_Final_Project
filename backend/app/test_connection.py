from sqlalchemy import text
from backend.app.database import engine

try:
    with engine.connect() as connection:

        result = connection.execute(text("SELECT version()"))

        version = result.fetchone()[0]

        print("Successfully connected to Gamelogged database!")
        print(f"PostgreSQL version: {version}")

except Exception as error:
    print("Database connection failed!")
    print(error)