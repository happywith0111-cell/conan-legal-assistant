import sqlite3

import main
from update_manager import _version


def test_version_comparison():
    assert _version("2.3.0") > _version("2.2.2")
    assert _version("2.3.0") == (2, 3, 0, 0)


def test_fresh_database_schema(monkeypatch, tmp_path):
    db_path = tmp_path / "fresh.db"
    monkeypatch.setattr(main, "DB_PATH", db_path)
    main.init_db()
    with sqlite3.connect(db_path) as conn:
        tables = {row[0] for row in conn.execute(
            "SELECT name FROM sqlite_master WHERE type='table'"
        )}
        assert {"cases", "events", "evidence", "documents", "payments",
                "chat_messages", "workflow_items", "app_users", "audit_log"} <= tables


def test_legacy_database_migration_preserves_case(monkeypatch, tmp_path):
    db_path = tmp_path / "legacy.db"
    with sqlite3.connect(db_path) as conn:
        conn.execute("CREATE TABLE cases (id INTEGER PRIMARY KEY, title TEXT NOT NULL, amount INTEGER DEFAULT 0, recovered INTEGER DEFAULT 0)")
        conn.execute("INSERT INTO cases(id,title,amount,recovered) VALUES(7,'기존 사건',500000,100000)")
        conn.execute("CREATE TABLE events (id INTEGER PRIMARY KEY, case_id INTEGER NOT NULL, event_date TEXT NOT NULL, stage TEXT, title TEXT, detail TEXT)")
        conn.execute("CREATE TABLE evidence (id INTEGER PRIMARY KEY, case_id INTEGER NOT NULL, filename TEXT NOT NULL, stored_path TEXT NOT NULL, kind TEXT, description TEXT, ocr_text TEXT)")
    monkeypatch.setattr(main, "DB_PATH", db_path)
    main.init_db()
    with sqlite3.connect(db_path) as conn:
        row = conn.execute("SELECT id,title,amount,recovered,track FROM cases WHERE id=7").fetchone()
        event_cols = {r[1] for r in conn.execute("PRAGMA table_info(events)")}
        evidence_cols = {r[1] for r in conn.execute("PRAGMA table_info(evidence)")}
    assert row[:4] == (7, "기존 사건", 500000, 100000)
    assert row[4] == "민사만"
    assert {"event_time", "reminder_minutes", "notified"} <= event_cols
    assert "sha256" in evidence_cols

def test_workspace_groups_and_navigation_are_defined():
    source = open(main.__file__, encoding="utf-8").read()
    for label in ("업무 홈", "사건 관리", "문서·증거", "채권 회수", "코난 AI 비서"):
        assert label in source
    for key in ("dash", "cases", "workflow", "calendar", "judgment",
                "evidence", "review", "payments", "calc", "chat"):
        assert f'"{key}"' in source
    assert "def select_tab(self, key):" in source


def test_scanned_pdf_ocr_imports_tesseract_locally():
    source = open(main.__file__, encoding="utf-8").read()
    assert "import pytesseract" in source
    assert "OCR only pages without a text layer" in source
