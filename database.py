import os
import psycopg
from dotenv import load_dotenv

load_dotenv()


def get_connection():
    database_url = os.getenv("DATABASE_URL")

    if database_url:
        return psycopg.connect(database_url)

    return psycopg.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )


def insert_records(records):
    query = """
        INSERT INTO stop_delays (
            trip_id, route_id, start_date,
            stop_id, stop_sequence, delay, timestamp
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        ON CONFLICT (
            trip_id, start_date, stop_sequence, timestamp
        ) DO NOTHING;
    """

    values = []

    for record in records:
        if any(record.get(key) is None for key in (
            "trip_id", "route_id", "start_date",
            "stop_sequence", "delay", "timestamp"
        )):
            continue

        values.append((
            record["trip_id"],
            record["route_id"],
            record["start_date"],
            record["stop_id"],
            record["stop_sequence"],
            record["delay"],
            record["timestamp"]
        ))

    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.executemany(query, values)
            inserted = cursor.rowcount

    return inserted


if __name__ == "__main__":
    try:
        with get_connection() as conn:
            print("Database connected successfully")

    except psycopg.Error as e:
        print("Database connection failed:", e)