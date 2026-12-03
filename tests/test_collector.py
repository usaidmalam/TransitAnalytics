from unittest.mock import patch
import requests

from collector import fetch_data, extract_stop_delays


def sample_data(delay):
    return {
        "entity": [
            {
                "trip_update": {
                    "trip": {
                        "trip_id": "1001",
                        "route_id": "102",
                        "start_date": "20261203"
                    },
                    "timestamp": 1796250000,
                    "stop_time_update": [
                        {
                            "stop_id": "STOP01",
                            "stop_sequence": 1,
                            "arrival": {
                                "delay": delay
                            }
                        }
                    ]
                }
            }
        ]
    }


def test_extract_stop_delay():
    records = extract_stop_delays(sample_data(120))

    assert len(records) == 1
    assert records[0]["delay"] == 120
    assert records[0]["route_id"] == "102"
    assert records[0]["trip_id"] == "1001"


def test_negative_delay():
    records = extract_stop_delays(sample_data(-60))

    assert records[0]["delay"] == -60


def test_zero_delay():
    records = extract_stop_delays(sample_data(0))

    assert records[0]["delay"] == 0


def test_missing_delay():
    records = extract_stop_delays(sample_data(None))

    assert records == []


def test_empty_feed():
    assert extract_stop_delays({"entity": []}) == []


def test_missing_trip_update():
    data = {
        "entity": [{"trip_update": None}]
    }

    assert extract_stop_delays(data) == []


@patch("collector.requests.get")
def test_successful_request(mock_get):
    mock_get.return_value.status_code = 200
    mock_get.return_value.json.return_value = {
        "entity": []
    }

    assert fetch_data("https://example.com") == {
        "entity": []
    }


@patch("collector.requests.get")
def test_failed_request(mock_get):
    mock_get.return_value.status_code = 503

    assert fetch_data("https://example.com") is None


@patch("collector.requests.get")
def test_connection_error(mock_get):
    mock_get.side_effect = requests.exceptions.ConnectionError

    assert fetch_data("https://example.com") is None