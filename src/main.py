
import logging
from datetime import datetime, timezone

from extract import extract_all_tables
from load import load_all_tables
from logger import record_pipeline_run


logging.basicConfig(
    filename="logs/pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def main():
    start_time = datetime.now(timezone.utc)
    extraction_cutoff = start_time

    rows_read = 0
    rows_loaded = None
    status = "failed"
    error_message = None

    print("Starting retail data pipeline...")

    try:
        print("Extracting data from Supabase...")

        extracted_data = extract_all_tables(
            extraction_cutoff
        )

        rows_read = sum(
            len(df) for df in extracted_data.values()
        )

        print("Loading data into warehouse...")

        load_all_tables(
            extracted_data,
            extraction_cutoff
        )

        rows_loaded = rows_read
        status = "success"

        print("\nPipeline completed successfully!")

        for table_name, dataframe in extracted_data.items():
            print(f"{table_name}: {len(dataframe)} rows")

    except Exception as error:
        error_message = str(error)

        logging.exception("Pipeline failed.")

        print(
            "Pipeline failed. Check logs/pipeline.log"
        )

    finally:
        end_time = datetime.now(timezone.utc)

        try:
            record_pipeline_run(
                start_time,
                end_time,
                rows_read,
                rows_loaded,
                status,
                error_message
            )

            print(f"ETL run recorded: {status}")

        except Exception:
            logging.exception(
                "Could not save ETL run record."
            )

        logging.info(f"Pipeline status: {status}")
        logging.info(
            f"Pipeline duration: {end_time - start_time}"
        )


if __name__ == "__main__":
    main()
