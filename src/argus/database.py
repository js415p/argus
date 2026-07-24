"""Database operations for Argus."""

import json
import sqlite3
from datetime import datetime
from pathlib import Path
from typing import Any, Optional

from argus.config import settings
from argus.logger import get_logger

logger = get_logger(__name__)


def get_connection() -> sqlite3.Connection:
    """Get a database connection."""
    db_path = Path(settings.db_path)
    db_path.parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(str(db_path))


def init_db() -> None:
    """Initialize the database schema."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.executescript(
        """
        CREATE TABLE IF NOT EXISTS goals (
            id TEXT PRIMARY KEY,
            title TEXT NOT NULL,
            description TEXT NOT NULL,
            constraints TEXT,
            preferences TEXT,
            created_at TIMESTAMP,
            status TEXT CHECK(status IN ('pending', 'clarifying', 'active', 'completed'))
        );

        CREATE TABLE IF NOT EXISTS sources (
            id TEXT PRIMARY KEY,
            type TEXT NOT NULL CHECK(type IN ('web', 'government', 'academic', 'industry', 'expert', 'community', 'news', 'document')),
            name TEXT NOT NULL,
            url TEXT,
            credibility REAL CHECK(credibility >= 0.0 AND credibility <= 1.0),
            last_updated TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS evidence (
            id TEXT PRIMARY KEY,
            goal_id TEXT REFERENCES goals(id),
            source_id TEXT REFERENCES sources(id),
            content TEXT NOT NULL,
            metadata TEXT,
            confidence REAL CHECK(confidence >= 0.0 AND confidence <= 1.0),
            collected_at TIMESTAMP,
            validated BOOLEAN DEFAULT FALSE
        );

        CREATE TABLE IF NOT EXISTS experts (
            id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            field TEXT NOT NULL,
            affiliation TEXT,
            influence REAL CHECK(influence >= 0.0 AND influence <= 1.0),
            citation_count INTEGER DEFAULT 0,
            recent_activity TIMESTAMP,
            expertise_score REAL CHECK(expertise_score >= 0.0 AND expertise_score <= 1.0)
        );

        CREATE TABLE IF NOT EXISTS research_plans (
            id TEXT PRIMARY KEY,
            goal_id TEXT REFERENCES goals(id),
            search_queries TEXT,
            target_sources TEXT,
            strategy TEXT,
            estimated_duration INTEGER,
            created_at TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS reports (
            id TEXT PRIMARY KEY,
            goal_id TEXT REFERENCES goals(id),
            title TEXT NOT NULL,
            summary TEXT,
            conclusion TEXT,
            confidence_score REAL CHECK(confidence_score >= 0.0 AND confidence_score <= 1.0),
            generated_at TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS conflicts (
            id TEXT PRIMARY KEY,
            report_id TEXT REFERENCES reports(id),
            evidence_ids TEXT,
            topic TEXT NOT NULL,
            description TEXT,
            resolution TEXT
        );

        CREATE INDEX IF NOT EXISTS idx_evidence_goal ON evidence(goal_id);
        CREATE INDEX IF NOT EXISTS idx_evidence_source ON evidence(source_id);
        CREATE INDEX IF NOT EXISTS idx_sources_type ON sources(type);
        CREATE INDEX IF NOT EXISTS idx_experts_field ON experts(field);
        CREATE INDEX IF NOT EXISTS idx_goals_status ON goals(status);
        CREATE INDEX IF NOT EXISTS idx_reports_goal ON reports(goal_id);
        """
    )

    conn.commit()
    conn.close()
    logger.info("Database initialized successfully")


def save_goal(goal_id: str, title: str, description: str, status: str, 
              constraints: list[str] | None = None, preferences: dict | None = None) -> None:
    """Save a goal to the database."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT OR REPLACE INTO goals (id, title, description, constraints, preferences, created_at, status) VALUES (?, ?, ?, ?, ?, ?, ?)",
        (goal_id, title, description, json.dumps(constraints or []), json.dumps(preferences or {}),
         datetime.utcnow().isoformat(), status),
    )
    conn.commit()
    conn.close()
    logger.info(f"Goal saved: {goal_id}")


def save_source(source_id: str, source_type: str, name: str, url: str | None = None, 
                credibility: float = 0.5) -> None:
    """Save a source to the database."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT OR REPLACE INTO sources (id, type, name, url, credibility, last_updated) VALUES (?, ?, ?, ?, ?, ?)",
        (source_id, source_type, name, url, credibility, datetime.utcnow().isoformat()),
    )
    conn.commit()
    conn.close()


def save_evidence(evidence_id: str, goal_id: str, source_id: str, content: str,
                  confidence: float = 0.5, metadata: dict | None = None) -> None:
    """Save evidence to the database."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT OR REPLACE INTO evidence (id, goal_id, source_id, content, metadata, confidence, collected_at, validated) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
        (evidence_id, goal_id, source_id, content, json.dumps(metadata or {}),
         confidence, datetime.utcnow().isoformat(), False),
    )
    conn.commit()
    conn.close()
    logger.info(f"Evidence saved: {evidence_id}")


def save_report(report_id: str, goal_id: str, title: str, summary: str, 
                conclusion: str, confidence_score: float) -> None:
    """Save a report to the database."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT OR REPLACE INTO reports (id, goal_id, title, summary, conclusion, confidence_score, generated_at) VALUES (?, ?, ?, ?, ?, ?, ?)",
        (report_id, goal_id, title, summary, conclusion, confidence_score, datetime.utcnow().isoformat()),
    )
    conn.commit()
    conn.close()
    logger.info(f"Report saved: {report_id}")


def save_expert(expert_id: str, name: str, field: str, affiliation: str | None = None,
                influence: float = 0.5, citation_count: int = 0, expertise_score: float = 0.5) -> None:
    """Save an expert to the database."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT OR REPLACE INTO experts (id, name, field, affiliation, influence, citation_count, recent_activity, expertise_score) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
        (expert_id, name, field, affiliation, influence, citation_count,
         datetime.utcnow().isoformat(), expertise_score),
    )
    conn.commit()
    conn.close()


def get_experts_by_field(field: str) -> list[dict[str, Any]]:
    """Get experts by field."""
    conn = get_connection()
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM experts WHERE field = ? ORDER BY expertise_score DESC",
        (field,),
    )
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]


def update_expert_scores(expert_id: str, influence: float | None = None, 
                         expertise_score: float | None = None) -> None:
    """Update expert scores."""
    conn = get_connection()
    cursor = conn.cursor()
    
    updates = []
    params = []
    
    if influence is not None:
        updates.append("influence = ?")
        params.append(influence)
    if expertise_score is not None:
        updates.append("expertise_score = ?")
        params.append(expertise_score)
    
    updates.append("recent_activity = ?")
    params.append(datetime.utcnow().isoformat())
    
    params.append(expert_id)
    
    cursor.execute(f"UPDATE experts SET {', '.join(updates)} WHERE id = ?", params)
    conn.commit()
    conn.close()
