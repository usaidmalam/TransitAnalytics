# TransitAnalytics

[![Tests](https://github.com/usaidmalam/TransitAnalytics/actions/workflows/tests.yml/badge.svg)](https://github.com/usaidmalam/TransitAnalytics/actions/workflows/tests.yml)

**Live Demo:** [TransitAnalytics](https://transitanalytics.onrender.com)

**API Documentation:** [Swagger UI](https://transitanalytics.onrender.com/docs)

A full-stack transit analytics platform that tracks and analyzes
reported bus delays in London, Ontario using real-time London
Transit data.

## Overview

I built TransitAnalytics to explore how public transit data can
be collected, stored, and analyzed over time. The application
automatically collects stop-level transit updates, stores them
in PostgreSQL, and displays route statistics through an
interactive dashboard.

## Dashboard

![TransitAnalytics Dashboard](screenshots/dashboard.png)

## Features

- Automated transit data collection every five minutes
- Historical data storage with duplicate prevention
- Route-level delay statistics and historical trends
- REST API with interactive documentation
- Interactive charts and searchable route statistics
- Automatic dashboard refresh every 60 seconds
- Error handling and automated testing

## Tech Stack

**Backend:** Python, FastAPI, Requests, Psycopg

**Database:** PostgreSQL

**Frontend:** HTML, CSS, JavaScript, Chart.js

**Testing:** Pytest, HTTPX

**Version Control:** Git, GitHub

**CI:** GitHub Actions

## Architecture

```mermaid
flowchart TD
    A[London Transit API] --> B[Python ETL Pipeline]
    B --> C[PostgreSQL]
    C <--> D[FastAPI]
    D <--> E[Web Dashboard]
```

The data collection pipeline runs independently of the web
application, allowing data to accumulate even when nobody
is using the dashboard.

## Results

As of December 3, 2026:

- Stored over 134,000 stop-level transit updates.
- Tracked 35 bus routes and 1,330 distinct trip IDs.
- Processed over 29,000 records in a single API request.
- Database storage of approximately 24 MB, including indexes.

### Database Performance

Local benchmarks using PostgreSQL's `EXPLAIN ANALYZE`:

| Query | Execution Time |
|---|---:|
| Indexed route lookup | 1.262 ms |
| Full route aggregation | 35.744 ms |

Benchmarks were performed on approximately 134,000 records.

## Technical Challenges

One of the main challenges was that the trip-level delay
values consistently returned zero. After investigating the
API response, I switched to stop-level arrival delays, which
provided more useful data.

I also implemented database constraints to prevent duplicate
records when collecting data repeatedly.

## Getting Started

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

### 3. Set up the database

Create a PostgreSQL database named `transit_analytics`
and execute `schema.sql`.

Create a `.env` file in the project root:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=transit_analytics
DB_USER=postgres
DB_PASSWORD=your_password
```

### 4. Run the application

Start the data collection pipeline:

```powershell
.\venv\Scripts\python.exe pipeline.py
```

In a separate terminal, start the web server:

```powershell
.\venv\Scripts\python.exe -m uvicorn main:app --reload
```

Dashboard: http://127.0.0.1:8000/

API documentation: http://127.0.0.1:8000/docs

## Testing

```powershell
.\venv\Scripts\python.exe -m pytest -v
```

Tests cover data extraction, missing values, HTTP failures,
API responses, and parameter validation.

## Deployment

The application is hosted on Render with a cloud PostgreSQL
database provided by Neon.

The dashboard is publicly accessible, while data collection
runs independently through the Python ETL pipeline.

The free hosting instance may take longer to respond
after periods of inactivity.

## Limitations

The collected delays may represent predicted arrivals rather
than actual arrival times. The statistics are therefore not
official measures of transit reliability.

## Future Improvements

- Public deployment
- Live vehicle tracking and route maps
- Database query optimization
- Database integration testing

## Data Source

[London Transit Open Data](https://www.londontransit.ca/open-data/)

This is an independent project and is not affiliated with
the London Transit Commission.
