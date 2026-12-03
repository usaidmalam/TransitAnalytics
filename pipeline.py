import time
import logging

from collector import fetch_data, extract_stop_delays, url
from database import insert_records

INTERVAL = 300

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def collect_once():
    data = fetch_data(url)

    if data is None:
        logging.warning("No transit data received")
        return

    records = extract_stop_delays(data)
    inserted = insert_records(records)

    logging.info(
        "Retrieved %s records, inserted %s new records",
        len(records),
        inserted
    )


def run_pipeline():
    logging.info("Transit data pipeline started")

    while True:
        try:
            collect_once()

        except Exception:
            logging.exception("Collection failed")

        time.sleep(INTERVAL)


if __name__ == "__main__":
    try:
        run_pipeline()
    except KeyboardInterrupt:
        logging.info("Transit data pipeline stopped")