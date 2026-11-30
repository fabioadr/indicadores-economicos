-- GA4 property 257513458, filtered to the production apex and www hosts.
CREATE TABLE IF NOT EXISTS ga4_site_daily (
    date TEXT PRIMARY KEY,
    active_users INTEGER NOT NULL, new_users INTEGER NOT NULL,
    sessions INTEGER NOT NULL, engaged_sessions INTEGER NOT NULL,
    views INTEGER NOT NULL, event_count INTEGER NOT NULL, engagement_seconds INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS ga4_acquisition_daily (
    date TEXT NOT NULL, channel_group TEXT NOT NULL, source_medium TEXT NOT NULL,
    sessions INTEGER NOT NULL, engaged_sessions INTEGER NOT NULL, active_users INTEGER NOT NULL,
    PRIMARY KEY (date, channel_group, source_medium)
);

CREATE TABLE IF NOT EXISTS ga4_page_daily (
    date TEXT NOT NULL, page_path TEXT NOT NULL, canonical_path TEXT NOT NULL,
    views INTEGER NOT NULL, active_users INTEGER NOT NULL, engagement_seconds INTEGER NOT NULL,
    event_count INTEGER NOT NULL, PRIMARY KEY (date, page_path)
);

CREATE TABLE IF NOT EXISTS ga4_event_daily (
    date TEXT NOT NULL, event_name TEXT NOT NULL, event_count INTEGER NOT NULL,
    total_users INTEGER NOT NULL, PRIMARY KEY (date, event_name)
);

CREATE TABLE IF NOT EXISTS ga4_sync_log (
    start_date TEXT NOT NULL, end_date TEXT NOT NULL, property_id INTEGER NOT NULL,
    time_zone TEXT NOT NULL, fetched_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    site_rows INTEGER NOT NULL, acquisition_rows INTEGER NOT NULL,
    page_rows INTEGER NOT NULL, event_rows INTEGER NOT NULL,
    PRIMARY KEY (start_date, end_date)
);
