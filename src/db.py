
from sqlalchemy import create_engine
from sqlalchemy.engine import URL
import psycopg2

from config import SOURCE_DB, WAREHOUSE_DB


def get_source_engine():
    url = URL.create(
        drivername="postgresql+psycopg2",
        username=SOURCE_DB["user"],
        password=SOURCE_DB["password"],
        host=SOURCE_DB["host"],
        port=int(SOURCE_DB["port"]),
        database=SOURCE_DB["database"]
    )

    return create_engine(
        url,
        connect_args={
            "sslmode": SOURCE_DB["sslmode"],
            "connect_timeout": 15
        },
        pool_pre_ping=True
    )


def get_warehouse_engine():
    url = URL.create(
        drivername="postgresql+psycopg2",
        username=WAREHOUSE_DB["user"],
        password=WAREHOUSE_DB["password"],
        host=WAREHOUSE_DB["host"],
        port=int(WAREHOUSE_DB["port"]),
        database=WAREHOUSE_DB["database"]
    )

    return create_engine(
        url,
        connect_args={"connect_timeout": 15},
        pool_pre_ping=True
    )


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
