import requests
from database import insert_records

url = "http://gtfs.ltconline.ca/TripUpdate/TripUpdates.json"

def fetch_data(url):
    try:
        response = requests.get(url, timeout=10)

        print("Status code:", response.status_code)

        if response.status_code == 200:
            return response.json()
        else:
            print("Request failed")
            return None

    except requests.exceptions.RequestException as e:
        print("Unable to retrieve data:", e)
        return None

def extract_trips(data):
    trips = []

    for entity in data.get("entity", []):
        trip_update = entity.get("trip_update")

        if trip_update is None:
            continue

        trip = trip_update.get("trip") or {}

        record = {
            "trip_id": trip.get("trip_id"),
            "route_id": trip.get("route_id"),
            "delay": trip_update.get("delay"),
            "timestamp": trip_update.get("timestamp")
        }

        trips.append(record)

    return trips

def extract_stop_delays(data):
    records = []

    for entity in data.get("entity", []):
        trip_update = entity.get("trip_update")

        if trip_update is None:
            continue

        trip = trip_update.get("trip") or {}

        for stop in trip_update.get("stop_time_update") or []:
            arrival = stop.get("arrival") or {}
            delay = arrival.get("delay")

            if delay is None:
                continue

            record = {
                "trip_id": trip.get("trip_id"),
                "route_id": trip.get("route_id"),
                "start_date": trip.get("start_date"),
                "stop_id": stop.get("stop_id"),
                "stop_sequence": stop.get("stop_sequence"),
                "delay": delay,
                "timestamp": trip_update.get("timestamp")
            }

            records.append(record)

    return records

if __name__ == "__main__":
    data = fetch_data(url)

    if data is not None:
        records = extract_stop_delays(data)

        print("Total stop records:", len(records))

        inserted = insert_records(records)

        print("Records inserted:", inserted)
    else:
        print("No transit data available")