import sqlite3
from datetime import datetime
from pathlib import Path

from linkedin_agent.models import DraftPost


class DraftStore:
    def __init__(self, db_path: str) -> None:
        self.db_path = db_path
        self._init_db()

    def _connect(self) -> sqlite3.Connection:
        return sqlite3.connect(self.db_path)

    def _init_db(self) -> None:
        Path(self.db_path).touch(exist_ok=True)
        with self._connect() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS drafts (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    topic TEXT NOT NULL,
                    content TEXT NOT NULL,
                    status TEXT NOT NULL CHECK(status IN ('draft', 'approved', 'published')),
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL
                )
                """
            )

    def create_draft(self, topic: str, content: str) -> DraftPost:
        now = datetime.utcnow().isoformat()
        with self._connect() as conn:
            cur = conn.execute(
                """
                INSERT INTO drafts (topic, content, status, created_at, updated_at)
                VALUES (?, ?, 'draft', ?, ?)
                """,
                (topic, content, now, now),
            )
            draft_id = int(cur.lastrowid)

        return self.get_draft(draft_id)

    def list_drafts(self) -> list[DraftPost]:
        with self._connect() as conn:
            rows = conn.execute(
                """
                SELECT id, topic, content, status, created_at, updated_at
                FROM drafts
                ORDER BY created_at DESC
                """
            ).fetchall()

        return [self._row_to_draft(row) for row in rows]

    def get_draft(self, draft_id: int) -> DraftPost:
        with self._connect() as conn:
            row = conn.execute(
                """
                SELECT id, topic, content, status, created_at, updated_at
                FROM drafts
                WHERE id = ?
                """,
                (draft_id,),
            ).fetchone()

        if row is None:
            raise ValueError(f"Draft {draft_id} not found")

        return self._row_to_draft(row)

    def set_status(self, draft_id: int, status: str) -> DraftPost:
        now = datetime.utcnow().isoformat()
        with self._connect() as conn:
            cur = conn.execute(
                """
                UPDATE drafts
                SET status = ?, updated_at = ?
                WHERE id = ?
                """,
                (status, now, draft_id),
            )

            if cur.rowcount == 0:
                raise ValueError(f"Draft {draft_id} not found")

        return self.get_draft(draft_id)

    @staticmethod
    def _row_to_draft(row: tuple) -> DraftPost:
        return DraftPost(
            id=row[0],
            topic=row[1],
            content=row[2],
            status=row[3],
            created_at=datetime.fromisoformat(row[4]),
            updated_at=datetime.fromisoformat(row[5]),
        )
