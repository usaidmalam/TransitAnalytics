# TransitAnalytics

A full-stack transit analytics platform for London, Ontario,
using real-time public transportation data to analyze reported
bus delays and historical route performance.

## Overview

TransitAnalytics automatically collects GTFS-Realtime data
from London Transit, processes stop-level arrival updates,
and stores historical records in a PostgreSQL database.

A REST API provides access to transit statistics, which are
displayed through an interactive web dashboard.

## Features

### Data Engineering
- Automated ETL pipeline with five-minute collection intervals.
- Real-time GTFS-Realtime data ingestion.
- Structured stop-level delay extraction.
- HTTP error handling, request timeouts, and collection logging.
- Duplicate prevention through database constraints.

### Backend
- REST API developed using FastAPI.
- PostgreSQL database with indexed columns.
- Parameterized SQL queries.
- Route-level statistics and historical delay analysis.
- Interactive API documentation using Swagger UI.

### Frontend
- Responsive dashboard inspired by London Transit's website.
- Historical delay and route comparison charts.
- Searchable route statistics.
- Automatic dashboard refresh every 60 seconds.
- Configurable historical time ranges.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data collection and backend development |
| Requests | External API communication |
| PostgreSQL | Historical data storage |
| Psycopg | Python database integration |
| FastAPI | REST API development |
| Uvicorn | Application server |
| HTML and CSS | Frontend structure and styling |
| JavaScript | Frontend functionality |
| Chart.js | Data visualization |
| Git and GitHub | Version control |

## System Architecture

```mermaid
flowchart TD
    A[London Transit GTFS-Realtime API] --> B[Python Data Collector]
    B --> C[Data Extraction and Transformation]
    C --> D[PostgreSQL Database]
    D <--> E[FastAPI Backend]
    E <--> F[JavaScript Dashboard]
    G[Automated Collection Pipeline] --> B
```

The data collection pipeline operates separately from the web
application, allowing historical records to accumulate
independently of dashboard activity.

## Project Structure

```text
TransitAnalytics/
├── static/
│   ├── index.html
│   ├── style.css
│   └── script.js
├── collector.py
├── database.py
├── pipeline.py
├── main.py
├── schema.sql
├── requirements.txt
├── .gitignore
└── README.md
```

## Database Design

The PostgreSQL database stores stop-level transit updates,
including:

- Trip ID
- Route ID
- Service date
- Stop ID
- Stop sequence
- Reported arrival delay
- Source timestamp
- Collection timestamp

A composite unique constraint prevents duplicate stop-update
records. Database indexes support route and timestamp queries.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Analytics dashboard |
| GET | `/api/summary` | Overall transit statistics |
| GET | `/api/routes` | Statistics for all tracked routes |
| GET | `/api/routes/{route_id}` | Individual route statistics |
| GET | `/api/history?hours=24` | Historical delay statistics |
| GET | `/docs` | Interactive API documentation |

## Initial Results

During initial development and testing:

- Processed over 29,000 stop-level records in a single API request.
- Stored over 30,000 transit records in PostgreSQL.
- Collected transit information across 24 routes.
- Successfully integrated the data pipeline, database, REST API,
  and frontend dashboard.

## Engineering Challenges

### Data Quality

Initial testing revealed that all retrieved trip-level delay
values were zero.

Further investigation identified meaningful variation in
stop-level arrival delays. The collector was redesigned to
extract individual stop updates instead of relying on
trip-level delay values.

### Duplicate Prevention

Repeated API requests may return previously collected records.
A composite database constraint and conflict handling prevent
duplicate update keys from being inserted.

### Reliability

Request timeouts, exception handling, and collection logs allow
the pipeline to handle temporary failures and continue
subsequent collection attempts.

## Installation

### Prerequisites

- Python
- PostgreSQL
- Git

### 1. Clone the repository

```bash
git clone https://github.com/usaidmalam/TransitAnalytics.git
cd TransitAnalytics
```

### 2. Create a virtual environment

```powershell
python -m venv venv
```

### 3. Install dependencies

```powershell
.\venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 4. Configure PostgreSQL

Create a PostgreSQL database named `transit_analytics`
and execute the SQL statements in `schema.sql`.

Create a `.env` file in the project root:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=transit_analytics
DB_USER=postgres
DB_PASSWORD=your_password
```

Database credentials must not be committed to version control.

### 5. Start the data collection pipeline

```powershell
.\venv\Scripts\python.exe pipeline.py
```

### 6. Start the application

In a separate terminal, run:

```powershell
.\venv\Scripts\python.exe -m uvicorn main:app --reload
```

Open the dashboard at:

http://127.0.0.1:8000/

API documentation is available at:

http://127.0.0.1:8000/docs

## Data Source

Public transit data is provided by
[London Transit Open Data](https://www.londontransit.ca/open-data/).

## Limitations

- Reported delays may represent predicted rather than actual
  arrival times.
- Repeated updates may represent the same scheduled arrival
  at different points in time.
- Historical statistics depend on the available collection period.
- Data collection requires the pipeline and database to be running.
- The application does not provide official on-time performance
  measurements.

## Future Improvements

- Automated unit and integration testing.
- Minimum sample-size thresholds for route comparisons.
- Database performance benchmarking.
- Public deployment.
- Live vehicle tracking and route maps.

## Project Status

Functional full-stack prototype. Further testing, optimization,
and deployment are planned.

## Disclaimer

TransitAnalytics is an independent software project and is not
affiliated with the London Transit Commission.
