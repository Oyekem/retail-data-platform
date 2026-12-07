import os
import psycopg2

from config import SOURCE_DB

def test_connection():
    try:
        with psycopg2.connect(
            host=SOURCE_DB["host"],
            port=SOURCE_DB["port"],
            dbname=SOURCE_DB["database"],
            user=SOURCE_DB["user"],
            password=SOURCE_DB["password"],
            sslmode=SOURCE_DB["sslmode"],
            connect_timeout=15
        ) as conn:

            with conn.cursor() as cursor:
                cursor.execute(
                    "SELECT COUNT(*) FROM shop.customers;"
                )
                result = cursorpy.fetchone()

                print("Connection Successful!")
                print("Customers:", result[0])

    except Exception as error:
        print("Connection failed:", error)
        raise

if __name__ == "__main__":
    test_connection()