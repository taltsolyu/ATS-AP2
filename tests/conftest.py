import os
import sqlite3
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from database import init_db  # noqa: E402
from app import create_app  # noqa: E402


@pytest.fixture
def test_db(tmp_path, monkeypatch):
    db_path = tmp_path / "test.db"
    monkeypatch.setenv("DATABASE_URL", f"sqlite:///{db_path}")

    conn = sqlite3.connect(db_path, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    init_db(conn)

    yield conn

    conn.close()
    if db_path.exists():
        db_path.unlink()


@pytest.fixture
def client(test_db):
    app = create_app()
    app.config.update(TESTING=True)
    return app.test_client()
