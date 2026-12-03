# TransitAnalytics

[![Tests](https://github.com/usaidmalam/TransitAnalytics/actions/workflows/tests.yml/badge.svg)](https://github.com/usaidmalam/TransitAnalytics/actions/workflows/tests.yml)

A web application that collects and analyzes public transit
delays in London, Ontario.

**Live Demo:** [TransitAnalytics](https://transitanalytics.onrender.com)

**API Documentation:** [Swagger UI](https://transitanalytics.onrender.com/docs)

## About

I built TransitAnalytics to better understand data engineering,
backend development, and how real-time public transit data can
be used to analyze bus delays.

The application collects data from London Transit, stores
historical stop-level updates in PostgreSQL, and displays
the results through an interactive dashboard.

## Dashboard

![TransitAnalytics Dashboard](screenshots/dashboard.png)

## Features

- Automated transit data collection every five minutes
- Historical delay tracking and route statistics
- Duplicate record prevention
- Interactive charts and route search
- REST API with Swagger documentation
- Automatic dashboard refresh
- Automated testing with GitHub Actions

## Technologies

- Python, FastAPI, Requests, Psycopg
- PostgreSQL
- HTML, CSS, JavaScript, Chart.js
- Pytest, HTTPX
- GitHub Actions
- Render and Neon

## How It Works

The Python collection pipeline retrieves GTFS-Realtime data
from London Transit and extracts stop-level arrival delays.

The processed records are stored in PostgreSQL. FastAPI
queries the database and provides the results to the
JavaScript dashboard.

The collection pipeline runs separately from the web server.

## Results

As of December 3, 2026:

- 134,380 stored transit updates
- 35 bus routes tracked
- 1,330 distinct trip IDs
- Over 29,000 records processed in a single request
- 16 passing automated tests

Local PostgreSQL benchmarks:

| Query | Execution Time |
|---|---:|
| Indexed route lookup | 1.262 ms |
| Route aggregation | 35.744 ms |

Both benchmarks were individual runs on a local database
containing approximately 134,000 records.

## Challenges

During development, I noticed that the trip-level delay values
returned by the API were consistently zero. I switched to
stop-level arrival delays after examining the response data.

I also added database constraints to prevent duplicate records
when the same transit updates are retrieved more than once.

## Running Locally

### 1. Clone the repository

```bash
git clone https://github.com/usaidmalam/TransitAnalytics.git
cd TransitAnalytics
```

### 2. Install dependencies

```powershell
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 3. Configure PostgreSQL

Create a database named `transit_analytics` and execute
`schema.sql`.

Create a `.env` file in the project root:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=transit_analytics
DB_USER=postgres
DB_PASSWORD=your_password
```

Alternatively, use `DATABASE_URL` to connect to an existing
cloud PostgreSQL database.

Do not commit database credentials to GitHub.

### 4. Start the application

Run the data collection pipeline:

```powershell
.\venv\Scripts\python.exe pipeline.py
```

In a separate terminal, start the web server:

```powershell
.\venv\Scripts\python.exe -m uvicorn main:app --reload
```

Open http://127.0.0.1:8000/ in your browser.

## Testing

```powershell
.\venv\Scripts\python.exe -m pytest -v
```

Tests cover data extraction, missing values, connection failures,
API responses, and input validation. GitHub Actions runs the
tests automatically when changes are pushed.

## Deployment

The web application is hosted on Render and uses a Neon
PostgreSQL database.

Data collection runs separately from the hosted application.
New records are collected when the pipeline is running.

The website may take a minute to load after inactivity due
to the free hosting plan.

## Limitations

Reported delays can include predicted arrivals rather than
actual arrival times. Multiple updates may also refer to
the same scheduled arrival.

The statistics are not official measures of transit reliability.

## Data Source

[London Transit Open Data](https://www.londontransit.ca/open-data/)

This is an independent personal project and is not affiliated
with the London Transit Commission.
