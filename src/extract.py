
import logging
import time
import pandas as pd

from datetime import datetime, timezone, timedelta
from sqlalchemy import text

from db import get_source_engine, get_warehouse_engine


FULL_LOAD_TABLES = ["categories", "products"]

INCREMENTAL_TABLES = [
    "customers",
    "addresses",
    "orders",
    "order_items",
    "payments"
]

CHUNK_SIZE = 1000
LOOKBACK_DAYS = 30


def extract_with_retries(
    extraction_function,
    table_name,
    *args,
    max_retries=3
):
    for attempt in range(max_retries + 1):
        try:
            return extraction_function(table_name, *args)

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
    engine = get_warehouse_engine()

    try:
        with engine.connect() as conn:
            result = conn.execute(
                text("""
                    SELECT last_updated_at
                    FROM staging.etl_watermarks
                    WHERE table_name = :table_name
                """),
                {"table_name": table_name}
            ).fetchone()

        if result is None:
            raise ValueError(
                f"No watermark found for {table_name}"
            )

        return result[0]

    finally:
        engine.dispose()


def extract_full_table(table_name):
    engine = get_source_engine()

    try:
        logging.info(f"Full extraction: {table_name}")

        query = text(
            f'SELECT * FROM shop."{table_name}"'
        )

        with engine.connect() as conn:
            df = pd.read_sql_query(query, conn)

        print(f"Extracted {table_name}: {len(df)} rows")
        return df

    except Exception:
        logging.exception(f"Failed to extract {table_name}")
        raise

    finally:
        engine.dispose()


def extract_incremental_table(table_name, extraction_cutoff):
    stored_watermark = get_watermark(table_name)

    if stored_watermark.tzinfo is None:
        stored_watermark = stored_watermark.replace(
            tzinfo=timezone.utc
        )

    lower_bound = (
        min(stored_watermark, extraction_cutoff)
        - timedelta(days=LOOKBACK_DAYS)
    )

    engine = get_source_engine()

    query = text(f"""
        SELECT *
        FROM shop."{table_name}"
        WHERE updated_at >= :lower_bound
          AND updated_at <= :extraction_cutoff
        ORDER BY updated_at
    """)

    try:
        logging.info(
            f"Incremental extraction: {table_name}, "
            f"lower bound: {lower_bound}, "
            f"cutoff: {extraction_cutoff}"
        )

        with engine.connect() as conn:

            if table_name == "order_items":

                chunks = pd.read_sql_query(
                    query,
                    conn,
                    params={
                        "lower_bound": lower_bound,
                        "extraction_cutoff": extraction_cutoff
                    },
                    chunksize=CHUNK_SIZE
                )

                dataframes = list(chunks)

                if not dataframes:
                    df = pd.DataFrame()
                else:
                    df = pd.concat(
                        dataframes,
                        ignore_index=True
                    )

            else:
                df = pd.read_sql_query(
                    query,
                    conn,
                    params={
                        "lower_bound": lower_bound,
                        "extraction_cutoff": extraction_cutoff
                    }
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
        engine.dispose()


def extract_all_tables(extraction_cutoff):
    extracted_data = {}

    for table in FULL_LOAD_TABLES:
        extracted_data[table] = extract_with_retries(
            extract_full_table,
            table
        )

    for table in INCREMENTAL_TABLES:
        extracted_data[table] = extract_with_retries(
            extract_incremental_table,
            table,
            extraction_cutoff
        )

    return extracted_data
