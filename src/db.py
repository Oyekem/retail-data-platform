
import psycopg2

from config import SOURCE_DB, WAREHOUSE_DB


def get_source_connection():
    return psycopg2.connect(
        host=SOURCE_DB["host"],
        port=SOURCE_DB["port"],
        dbname=SOURCE_DB["database"],
        user=SOURCE_DB["user"],
        password=SOURCE_DB["password"],
        sslmode=SOURCE_DB["sslmode"],
        connect_timeout=15
    )


def get_warehouse_connection():
    return psycopg2.connect(
        host=WAREHOUSE_DB["host"],
        port=WAREHOUSE_DB["port"],
        dbname=WAREHOUSE_DB["database"],
        user=WAREHOUSE_DB["user"],
        password=WAREHOUSE_DB["password"],
        connect_timeout=15
    )
