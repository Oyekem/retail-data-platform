
from db import get_warehouse_connection


def record_pipeline_run(started_at, ended_at, rows_read, rows_loaded, status, error_message=None):
    conn = None

    try:
        conn = get_warehouse_connection()

        with conn.cursor() as cursor:
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS staging.etl_runs (
                    run_id BIGSERIAL PRIMARY KEY,
                    started_at TIMESTAMPTZ NOT NULL,
                    ended_at TIMESTAMPTZ NOT NULL,
                    rows_read INTEGER NOT NULL,
                    rows_loaded INTEGER,
                    status TEXT NOT NULL,
                    error_message TEXT
                )
            """)

            cursor.execute("""
                INSERT INTO staging.etl_runs (
                    started_at,
                    ended_at,
                    rows_read,
                    rows_loaded,
                    status,
                    error_message
                )
                VALUES (%s, %s, %s, %s, %s, %s)
            """, (
                started_at,
                ended_at,
                rows_read,
                rows_loaded,
                status,
                error_message
            ))

        conn.commit()

    except Exception:
        if conn:
            conn.rollback()
        raise

    finally:
        if conn:
            conn.close()
