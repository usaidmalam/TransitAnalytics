import requests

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

data = fetch_data(url)

if data is not None:
    trips = extract_trips(data)

    print("Total trips:", len(trips))

    late = 0
    early = 0
    zero = 0
    missing = 0

    for trip in trips:
        delay = trip["delay"]

        if delay is None:
            missing += 1
        elif delay > 0:
            late += 1
        elif delay < 0:
            early += 1
        else:
            zero += 1

    print("Positive delays:", late)
    print("Negative delays:", early)
    print("Zero delays:", zero)
    print("Missing delay data:", missing)

else:
    print("No transit data available")