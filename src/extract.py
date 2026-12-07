
import pandas as pd
import logging

from db import get_source_connection


TABLES = [
    "categories",
    "customers",
    "addresses",
    "products",
    "orders",
    "order_items",
    "payments"
]


def extract_table(table_name):
    conn = None

    try:
        logging.info(f"Extracting table: {table_name}")

        conn = get_source_connection()

        query = f'SELECT * FROM shop."{table_name}"'

        df = pd.read_sql_query(query, conn)

        logging.info(
            f"Extracted {len(df)} rows from {table_name}"
        )

        print(f"Extracted {table_name}: {len(df)} rows")

        return df

    except Exception:
        logging.exception(f"Failed to extract {table_name}")
        raise

    finally:
        if conn:
            conn.close()


def extract_all_tables():
    extracted_data = {}

    for table in TABLES:
        extracted_data[table] = extract_table(table)

    return extracted_data
