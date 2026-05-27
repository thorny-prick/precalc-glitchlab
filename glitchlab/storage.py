"""SQLite persistence for PreCalc GlitchLab.

SQLite is built into Python, so it keeps the project local and offline-friendly.
"""

from __future__ import annotations

import sqlite3
from pathlib import Path
from datetime import datetime
from typing import Iterable

DB_PATH = Path("glitchlab_data.db")


def connect(db_path: Path = DB_PATH) -> sqlite3.Connection:
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn


def init_db(db_path: Path = DB_PATH) -> None:
    with connect(db_path) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT NOT NULL,
                user_input TEXT NOT NULL,
                interpreted_as TEXT,
                final_answer TEXT,
                method TEXT,
                tags TEXT,
                saved_markdown TEXT
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT NOT NULL,
                title TEXT NOT NULL,
                body TEXT NOT NULL,
                tag TEXT DEFAULT 'general',
                review_later INTEGER DEFAULT 0,
                confusing INTEGER DEFAULT 0
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS favorite_formulas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT NOT NULL,
                name TEXT NOT NULL,
                formula TEXT NOT NULL,
                topic TEXT
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS practice_progress (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT NOT NULL,
                topic TEXT NOT NULL,
                difficulty TEXT,
                question TEXT NOT NULL,
                correct INTEGER DEFAULT 0,
                marked_confusing INTEGER DEFAULT 0
            )
            """
        )
        conn.commit()


def now() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def save_history(user_input: str, interpreted_as: str, final_answer: str, method: str, tags: Iterable[str], saved_markdown: str) -> None:
    with connect() as conn:
        conn.execute(
            """
            INSERT INTO history (created_at, user_input, interpreted_as, final_answer, method, tags, saved_markdown)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (now(), user_input, interpreted_as, final_answer, method, ",".join(tags), saved_markdown),
        )
        conn.commit()


def add_note(title: str, body: str, tag: str = "general", review_later: bool = False, confusing: bool = False) -> None:
    with connect() as conn:
        conn.execute(
            """
            INSERT INTO notes (created_at, title, body, tag, review_later, confusing)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (now(), title, body, tag, int(review_later), int(confusing)),
        )
        conn.commit()


def favorite_formula(name: str, formula: str, topic: str) -> None:
    with connect() as conn:
        conn.execute(
            """
            INSERT INTO favorite_formulas (created_at, name, formula, topic)
            VALUES (?, ?, ?, ?)
            """,
            (now(), name, formula, topic),
        )
        conn.commit()


def save_practice(topic: str, difficulty: str, question: str, correct: bool, marked_confusing: bool = False) -> None:
    with connect() as conn:
        conn.execute(
            """
            INSERT INTO practice_progress (created_at, topic, difficulty, question, correct, marked_confusing)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (now(), topic, difficulty, question, int(correct), int(marked_confusing)),
        )
        conn.commit()


def fetch_table(table: str, limit: int = 50) -> list[dict]:
    allowed = {"history", "notes", "favorite_formulas", "practice_progress"}
    if table not in allowed:
        raise ValueError("Invalid table name.")
    with connect() as conn:
        rows = conn.execute(f"SELECT * FROM {table} ORDER BY id DESC LIMIT ?", (limit,)).fetchall()
    return [dict(row) for row in rows]


def mastery_summary() -> dict[str, dict[str, int]]:
    with connect() as conn:
        rows = conn.execute(
            """
            SELECT topic,
                   COUNT(*) AS attempts,
                   SUM(correct) AS correct,
                   SUM(marked_confusing) AS confusing
            FROM practice_progress
            GROUP BY topic
            """
        ).fetchall()
    return {row["topic"]: {"attempts": row["attempts"], "correct": row["correct"] or 0, "confusing": row["confusing"] or 0} for row in rows}
