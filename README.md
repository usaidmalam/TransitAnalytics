# TransitAnalytics

A transit reliability analytics platform for London, Ontario.

## Overview

TransitAnalytics aims to collect real-time public transit data,
store historical records, and analyze bus route reliability.

## Planned Features

- Real-time transit data collection
- Historical delay tracking
- Route reliability statistics
- Interactive analytics dashboard

## Technologies

- Python
- Requests

## Current Features

- Retrieves real-time trip updates from London Transit.
- Handles HTTP errors and connection failures.
- Extracts trip IDs, route IDs, reported delays, and timestamps.
- Checks the distribution of reported delay values.
- Extracts stop-level arrival delays from real-time trip updates.
- Associates delay records with routes, trips, stops, and timestamps.
- Successfully processed over 29,000 stop-level records in a single request.
- Automated ETL pipeline for collecting historical transit data.
- PostgreSQL storage with duplicate prevention.
- Configurable collection intervals and error logging.
- REST API built with FastAPI.
- Route-level delay statistics and historical analytics.
- Parameterized SQL queries for database access.
- Automatically generated interactive API documentation.

## Current Limitations

- Trip-level delay values were consistently zero during initial testing.
- Stop-level delays are used instead because they contain more variation.
- Reported arrival delays may represent predictions rather than actual arrivals.
- Historical data storage has not yet been implemented.

## Project Status

Currently in development.
