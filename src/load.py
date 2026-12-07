
import logging

from sqlalchemy import create_engine
from sqlalchemy.engine import URL

from config import WAREHOUSE_DB


def get_warehouse_engine():
    connection_url = URL.create(
        drivername="postgresql+psycopg2",
        username=WAREHOUSE_DB["user"],
        password=WAREHOUSE_DB["password"],
        host=WAREHOUSE_DB["host"],
        port=int(WAREHOUSE_DB["port"]),
        database=WAREHOUSE_DB["database"]
    )

    return create_engine(connection_url)


def load_table(table_name, dataframe, engine):
    try:
        logging.info(f"Loading table: {table_name}")

        dataframe.to_sql(
            name=table_name,
            con=engine,
            schema="staging",
            if_exists="replace",
            index=False,
            chunksize=1000,
            method="multi"
        )

        logging.info(
            f"Successfully loaded {len(dataframe)} rows "
            f"into staging.{table_name}"
        )

        print(f"Loaded {table_name}: {len(dataframe)} rows")

    except Exception:
        logging.exception(f"Failed to load staging.{table_name}")
        raise


def load_all_tables(extracted_data):
    engine = get_warehouse_engine()

    try:
        for table_name, dataframe in extracted_data.items():
            load_table(table_name, dataframe, engine)

    finally:
        engine.dispose()
