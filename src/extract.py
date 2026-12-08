import pandas as pd
import logging
import time
from datetime import datetime, timezone, timedelta
from db import get_source_connection, get_warehouse_connection



FULL_LOAD_TABLES = ["categories", "products"]

INCREMENTAL_TABLES = [
    "customers",
    "addresses",
    "orders",
    "order_items",
    "payments"
]

CHUNK_SIZE = 1000


def extract_with_retries(extraction_function, table_name, max_retries=3):
    for attempt in range(max_retries + 1):
        try:
            return extraction_function(table_name)

        except Exception:
            if attempt == max_retries:
                logging.exception(
                    f"Extraction permanently failed for {table_name}"
                )
                raise

            wait_seconds = 5 * (attempt + 1)

            logging.warning(
                f"Extraction attempt {attempt + 1} failed for "
                f"{table_name}. Retrying in {wait_seconds} seconds."
            )

            time.sleep(wait_seconds)

def get_watermark(table_name):
    conn = None

    try:
        conn = get_warehouse_connection()

        with conn.cursor() as cursor:
            cursor.execute(
                """
                SELECT last_updated_at
                FROM staging.etl_watermarks
                WHERE table_name = %s
                """,
                (table_name,)
            )

            result = cursor.fetchone()

        return result[0] if result else None

    finally:
        if conn:
            conn.close()


def extract_full_table(table_name):
    conn = None

    try:
        logging.info(f"Full extraction: {table_name}")

        conn = get_source_connection()

        query = f'SELECT * FROM shop."{table_name}"'

        df = pd.read_sql_query(query, conn)

        print(f"Extracted {table_name}: {len(df)} rows")

        return df

    except Exception:
        logging.exception(f"Failed to extract {table_name}")
        raise

    finally:
        if conn:
            conn.close()


def extract_incremental_table(table_name):
    stored_watermark = get_watermark(table_name)

    if stored_watermark is None:
        raise ValueError(
            f"No watermark found for {table_name}"
        )

    # Use a 30-day lookback to catch updates around the watermark
    

    watermark = min(stored_watermark, datetime.now(timezone.utc)) - timedelta(days=30)

    conn = None

    try:
        logging.info(
            f"Incremental extraction: {table_name}, "
            f"watermark: {watermark}"
        )

        conn = get_source_connection()

        query = f"""
            SELECT *
            FROM shop."{table_name}"
            WHERE updated_at >= %s
              AND updated_at <= CURRENT_TIMESTAMP
            ORDER BY updated_at
        """

        if table_name == "order_items":
            chunks = pd.read_sql_query(
                query,
                conn,
                params=(watermark,),
                chunksize=CHUNK_SIZE
            )

            dataframes = list(chunks)

            if not dataframes:
                return pd.DataFrame()

            df = pd.concat(dataframes, ignore_index=True)

        else:
            df = pd.read_sql_query(
                query,
                conn,
                params=(watermark,)
            )

        print(
            f"Incrementally extracted {table_name}: "
            f"{len(df)} rows"
        )

        return df

    except Exception:
        logging.exception(
            f"Failed incremental extraction: {table_name}"
        )
        raise

    finally:
        if conn:
            conn.close()


def extract_all_tables():
    extracted_data = {}

    for table in FULL_LOAD_TABLES:
        extracted_data[table] = extract_with_retries(
            extract_full_table,
            table
        )

    for table in INCREMENTAL_TABLES:
        extracted_data[table] = extract_with_retries(
            extract_incremental_table,
            table
        )

    return extracted_data