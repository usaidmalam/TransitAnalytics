from fastapi import FastAPI, HTTPException, Query
from psycopg.rows import dict_row
from database import get_connection
from pathlib import Path
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

app = FastAPI(
    title="TransitAnalytics API",
    description="London Transit delay analytics",
    version="1.0.0"
)

BASE_DIR = Path(__file__).resolve().parent

app.mount(
    "/static",
    StaticFiles(directory=BASE_DIR / "static"),
    name="static"
)

def run_query(query, params=None):
    with get_connection() as conn:
        with conn.cursor(row_factory=dict_row) as cursor:
            cursor.execute(query, params)
            return cursor.fetchall()


@app.get("/")
def home():
    return FileResponse(BASE_DIR / "static" / "index.html")


@app.get("/api/summary")
def get_summary():
    query = """
        SELECT
            COUNT(*) AS total_records,
            COUNT(DISTINCT route_id) AS total_routes,
            ROUND(AVG(delay) / 60.0, 2) AS average_delay,
            MAX(collected_at) AS last_updated
        FROM stop_delays;
    """

    return run_query(query)[0]


@app.get("/api/routes")
def get_routes():
    query = """
        SELECT
            route_id,
            COUNT(*) AS total_records,
            ROUND(AVG(delay) / 60.0, 2) AS average_delay,
            MAX(delay) AS maximum_delay
        FROM stop_delays
        GROUP BY route_id
        ORDER BY average_delay DESC;
    """

    return run_query(query)


@app.get("/api/routes/{route_id}")
def get_route(route_id: str):
    query = """
        SELECT
            route_id,
            COUNT(*) AS total_records,
            ROUND(AVG(delay) / 60.0, 2) AS average_delay,
            MAX(delay) AS maximum_delay,
            MIN(delay) AS minimum_delay
        FROM stop_delays
        WHERE route_id = %s
        GROUP BY route_id;
    """

    results = run_query(query, (route_id,))

    if not results:
        raise HTTPException(
            status_code=404,
            detail="Route not found"
        )

    return results[0]


@app.get("/api/history")
def get_history(hours: int = Query(24, ge=1, le=168)):
    query = """
        SELECT
            DATE_TRUNC('hour', collected_at) AS hour,
            ROUND(AVG(delay) / 60.0, 2) AS average_delay,
            COUNT(*) AS total_records
        FROM stop_delays
        WHERE collected_at >= NOW() - (%s * INTERVAL '1 hour')
        GROUP BY hour
        ORDER BY hour;
    """

    return run_query(query, (hours,))