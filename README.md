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

## Current Limitations

Trip-level delay values currently report zero for all
retrieved records. Stop-level arrival delays require
further investigation.

## Project Status

Currently in development.
