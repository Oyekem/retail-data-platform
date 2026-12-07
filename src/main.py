
import logging
from datetime import datetime

from extract import extract_all_tables
from load import load_all_tables


logging.basicConfig(
    filename="logs/pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def main():
    start_time = datetime.now()

    print("Starting retail data pipeline...")

    try:
        # STEP 1: Extract data
        print("Extracting data from Supabase...")
        extracted_data = extract_all_tables()

        # STEP 2: Load data into warehouse
        print("Loading data into warehouse...")
        load_all_tables(extracted_data)

        print("\nPipeline completed successfully!")

        for table_name, dataframe in extracted_data.items():
            print(f"{table_name}: {len(dataframe)} rows")

        logging.info("Pipeline completed successfully.")

    except Exception:
        logging.exception("Pipeline failed.")
        print("Pipeline failed. Check logs/pipeline.log")

    finally:
        duration = datetime.now() - start_time
        logging.info(f"Pipeline duration: {duration}")


if __name__ == "__main__":
    main()
