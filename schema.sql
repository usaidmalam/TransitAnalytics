CREATE TABLE IF NOT EXISTS stop_delays (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    trip_id TEXT NOT NULL,
    route_id TEXT NOT NULL,
    start_date DATE NOT NULL,
    stop_id TEXT,
    stop_sequence INTEGER NOT NULL,
    delay INTEGER NOT NULL,
    timestamp BIGINT NOT NULL,
    collected_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP,

    UNIQUE (trip_id, start_date, stop_sequence, timestamp)
);

CREATE INDEX IF NOT EXISTS idx_route_id
ON stop_delays(route_id);

CREATE INDEX IF NOT EXISTS idx_timestamp
ON stop_delays(timestamp);