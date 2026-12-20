from app.database.connection import get_connection
from psycopg2.extras import RealDictCursor
from app.models.user import User
def create_user(username: str, salt: str, hashed_password: str):
    with get_connection() as conn:
        with conn.cursor() as cursor:
            create_user_table(cursor=cursor)
            cursor.execute(
                """
                INSERT INTO users (username, salt, hashed_password)
                VALUES (%s, %s, %s)
                """,
                (username, salt, hashed_password)
            )

def create_user_table(cursor):
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS users(
        id SERIAL PRIMARY KEY,
        username VARCHAR(255) NOT NULL,
        salt BYTEA NOT NULL,
        hashed_password BYTEA NOT NULL
        )
        """
    )

def get_user_by_username(username: str) -> User | None:
    with get_connection() as conn:
        with conn.cursor(cursor_factory=RealDictCursor) as cursor:
            create_user_table(cursor)
            cursor.execute(
                """
                SELECT id, username, salt, hashed_password
                FROM users
                WHERE username = %s
                """,
                (username,)
            )
            user_data = cursor.fetchone()
            if user_data is None:
                return None
            user_data["salt"] = bytes(user_data["salt"])
            user_data["hashed_password"] = bytes(user_data["hashed_password"])
            return User(**user_data)
def get_user_by_id(id: int):
    with get_connection() as conn:
        with conn.cursor(cursor_factory=RealDictCursor) as cursor:
            cursor.execute(
                """
                SELECT id, username
                FROM users
                WHERE id = %s
                """,
                (id,)
            )
            user = cursor.fetchone()
            return user