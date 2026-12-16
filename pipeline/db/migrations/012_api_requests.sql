-- 012 — Request log per data API, and removal of a mismatched release date.

CREATE TABLE IF NOT EXISTS api_requests (
    id             INTEGER PRIMARY KEY AUTOINCREMENT,
    api            TEXT NOT NULL,          -- bcb_sgs | ibge_sidra | ibge_calendario
    indicator_code TEXT,                   -- NULL for calendar requests
    triggered_by   TEXT NOT NULL,
    requested_at   TEXT NOT NULL,          -- UTC, YYYY-MM-DDTHH:MM:SSZ
    status_code    INTEGER,
    outcome        TEXT NOT NULL           -- ok | rejected | http_error | transport_error
);

CREATE INDEX IF NOT EXISTS idx_api_requests_api_date
    ON api_requests(api, requested_at DESC);

-- The IBGE calendar matcher took IPCA-E ("Amplo Especial") for IPCA.
DELETE FROM release_dates WHERE title LIKE '%Especial%';
