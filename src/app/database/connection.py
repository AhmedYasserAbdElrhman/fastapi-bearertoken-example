from app.auth.config import settings
import psycopg2

def get_connection() -> psycopg2.extensions.connection:
    try:
        with psycopg2.connect(settings.database_url) as conn:
            print("Connected to PostgreSQL Server")
            return conn
    except (psycopg2.DatabaseError, Exception) as error:
        raise error

if __name__ == "__main":
    get_connection()