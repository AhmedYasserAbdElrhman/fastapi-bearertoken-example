from app.database.connection import get_connection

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
        CREATE TABLE IF NOT EXISTs users(
        id SERIAL PRIMARY KEY,
        username VARCHAR(255) NOT NULL,
        salt VARCHAR(255) NOT NULL,
        hashed_password VARCHAR(255) NOT NULL
        )
        """
    )