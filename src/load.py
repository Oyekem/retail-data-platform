
import logging
import pandas as pd

from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

from config import WAREHOUSE_DB


PRIMARY_KEYS = {
    "categories": "category_id",
    "customers": "customer_id",
    "addresses": "address_id",
    "products": "product_id",
    "orders": "order_id",
    "order_items": "order_item_id",
    "payments": "payment_id"
}

FULL_LOAD_TABLES = ["categories", "products"]

INCREMENTAL_TABLES = [
    "customers",
    "addresses",
    "orders",
    "order_items",
    "payments"
]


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


def load_table(table_name, dataframe, engine, advance_watermark=False):

    if table_name not in PRIMARY_KEYS:
        raise ValueError(f"Unknown table: {table_name}")

    if dataframe.empty:
        logging.info(f"No new records for {table_name}")
        print(f"No new records for {table_name}")
        return

    primary_key = PRIMARY_KEYS[table_name]
    temp_table = f"_{table_name}_load_tmp"

    columns = list(dataframe.columns)

    if primary_key not in columns:
        raise ValueError(
            f"Missing primary key {primary_key} in {table_name}"
        )

    if "updated_at" not in columns:
        raise ValueError(
            f"Missing updated_at column in {table_name}"
        )

    quoted_columns = ", ".join(
        f'"{col}"' for col in columns
    )

    update_columns = [
        col for col in columns if col != primary_key
    ]

    update_clause = ", ".join(
        f'"{col}" = EXCLUDED."{col}"'
        for col in update_columns
    )

    try:
        logging.info(f"Loading table: {table_name}")

        with engine.begin() as conn:

            dataframe.to_sql(
                name=temp_table,
                con=conn,
                schema="staging",
                if_exists="replace",
                index=False,
                chunksize=1000,
                method="multi"
            )

            upsert_sql = f"""
                INSERT INTO staging."{table_name}" ({quoted_columns})
                SELECT {quoted_columns}
                FROM staging."{temp_table}"
                ON CONFLICT ("{primary_key}")
                DO UPDATE SET {update_clause}
            """

            conn.execute(text(upsert_sql))

            conn.execute(
                text(f'DROP TABLE staging."{temp_table}"')
            )

        print(f"Loaded {table_name}: {len(dataframe)} rows")

        logging.info(
            f"Successfully loaded {len(dataframe)} rows "
            f"into staging.{table_name}"
        )

    except Exception:
        logging.exception(
            f"Failed to load staging.{table_name}"
        )
        raise


def update_watermarks(extracted_data, engine):

    try:
        with engine.begin() as conn:

            for table_name in INCREMENTAL_TABLES:

                dataframe = extracted_data[table_name]

                if dataframe.empty:
                    continue

                latest_updated_at = (
                    dataframe["updated_at"].dropna().max()
                )

                if pd.notna(latest_updated_at):

                    conn.execute(
                        text("""
                            UPDATE staging.etl_watermarks
                            SET last_updated_at = GREATEST(
                                last_updated_at,
                                :latest_updated_at
                            )
                            WHERE table_name = :table_name
                        """),
                        {
                            "latest_updated_at": latest_updated_at,
                            "table_name": table_name
                        }
                    )

        logging.info("All incremental watermarks updated successfully.")

    except Exception:
        logging.exception("Failed to update incremental watermarks.")
        raise


def load_all_tables(extracted_data):

    engine = get_warehouse_engine()

    try:

        # Load full-refresh tables first.
        for table_name in FULL_LOAD_TABLES:
            load_table(
                table_name,
                extracted_data[table_name],
                engine
            )

        # Load all incremental tables.
        for table_name in INCREMENTAL_TABLES:
            load_table(
                table_name,
                extracted_data[table_name],
                engine
            )

        # Advance watermarks only after every table has loaded.
        update_watermarks(extracted_data, engine)

    finally:
        engine.dispose()
