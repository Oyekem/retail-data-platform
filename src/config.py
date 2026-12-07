import os
from dotenv import load_dotenv

load_dotenv()

SOURCE_DB = {
    "host": os.getenv("SOURCE_DB_HOST"),
    "port": os.getenv("SOURCE_DB_PORT"),
    "database": os.getenv("SOURCE_DB_NAME"),
    "user": os.getenv("SOURCE_DB_USER"),
    "password": os.getenv("SOURCE_DB_PASSWORD"),
    "sslmode": os.getenv("SOURCE_DB_SSLMODE", "require")
}

WAREHOUSE_DB = {
    "host": os.getenv("WAREHOUSE_DB_HOST"),
    "port": os.getenv("WAREHOUSE_DB_PORT"),
    "database": os.getenv("WAREHOUSE_DB_NAME"),
    "user": os.getenv("WAREHOUSE_DB_USER"),
    "password": os.getenv("WAREHOUSE_DB_PASSWORD")
}
