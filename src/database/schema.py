"""
Database schema definitions

This module contains The SQL statements required to create
the application's database tables.
"""

DATABASE_SCHEMA = """
CREATE TABLE IF NOT EXISTS Account (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    username TEXT, 
    email TEXT,
    password TEXT NOT NULL,
    website_url TEXT,
    category TEXT,
    notes TEXT,
    favorite INTEGER DEFAULT 0,
    archived INTEGER DEFAULT 0,
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS Security (
    id INTEGER PRIMARY KEY,
    password_hash TEXT NOT NULL,
    salt TEXT NOT NULL,
    created_at TEXT NOT NULL
);
"""