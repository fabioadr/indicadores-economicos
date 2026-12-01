import sqlite3
from contextlib import closing
from datetime import date
from pathlib import Path

from pipeline.ga4.editorial import Window, coverage, pages, queries

MIGRATIONS = Path(__file__).resolve().parents[2] / "db" / "migrations"


def test_editorial_windows_do_not_multiply_page_or_query_metrics() -> None:
    with closing(sqlite3.connect(":memory:")) as conn:
        conn.row_factory = sqlite3.Row
        conn.create_function("fold", 1, str.casefold)
        for name in ("010_gsc_tables.sql", "011_ga4_daily.sql"):
            conn.executescript((MIGRATIONS / name).read_text())
        conn.executescript("""
            INSERT INTO gsc_page_daily VALUES
                ('2026-11-03', 'alias-1', '/a/', 1, 10, 0.1, 10),
                ('2026-11-03', 'alias-2', '/a/', 2, 10, 0.2, 20);
            INSERT INTO ga4_page_daily VALUES
                ('2026-11-03','/a','/a/',4,1,10,4),
                ('2026-11-03','/a/','/a/',3,1,9,3),
                ('2026-11-03','/b/','/b/',1,1,1,1);
            INSERT INTO gsc_query_daily VALUES
                ('2026-11-02','índice',0,5,0,40),
                ('2026-11-03','índice',1,10,0.1,5),
                ('2026-11-04','índice',1,30,0.0333,15),
                ('2026-11-04','índice novo',0,3,0,20);
            INSERT INTO ga4_sync_log VALUES
                ('2026-11-01','2026-11-02','257513458','America/Sao_Paulo','now',0,0,0,0),
                ('2026-11-02','2026-11-03','257513458','America/Sao_Paulo','now',0,0,0,0);
        """)
        current = Window(date(2026, 11, 3), date(2026, 11, 4))
        previous = Window(date(2026, 11, 1), date(2026, 11, 2))
        assert len(coverage(conn)["ga4"]) == 3
        a, b = pages(conn, current, None, 2)
        assert (a["impressions"], a["clicks"], a["ctr_pct"], a["views"]) == (
            20,
            3,
            15,
            7,
        )
        assert b["impressions"] is None
        result = queries(conn, current, previous, None, ["ÍNDICE"], 2)
        assert result[0]["position"] == 12.5
        assert result[0]["previous_impressions"] == 5
        assert result[1]["previous_impressions"] is None
        assert queries(conn, current, previous, None, [], 2, new_only=True) == [
            result[1]
        ]
