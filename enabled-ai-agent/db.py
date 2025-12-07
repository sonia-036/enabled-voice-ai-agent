import sqlite3
import os
from datetime import datetime
from typing import List, Tuple, Optional

DB_FILE = "agent_conversations.db"


def init_db():
    """Initialize the database with conversation history table."""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS conversations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_input TEXT NOT NULL,
            agent_response TEXT NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            audio_input_path TEXT,
            audio_output_path TEXT
        )
    ''')
    
    conn.commit()
    conn.close()


def save_conversation(user_input: str, agent_response: str, 
                     audio_input: Optional[str] = None, 
                     audio_output: Optional[str] = None) -> None:
    """Save conversation to database."""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT INTO conversations 
        (user_input, agent_response, audio_input_path, audio_output_path)
        VALUES (?, ?, ?, ?)
    ''', (user_input, agent_response, audio_input, audio_output))
    
    conn.commit()
    conn.close()


def get_conversation_history(limit: int = 10) -> List[Tuple]:
    """Retrieve conversation history from database."""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT id, user_input, agent_response, timestamp 
        FROM conversations 
        ORDER BY timestamp DESC 
        LIMIT ?
    ''', (limit,))
    
    results = cursor.fetchall()
    conn.close()
    return results


def clear_old_conversations(days: int = 30) -> None:
    """Clear conversations older than specified days."""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    
    cursor.execute('''
        DELETE FROM conversations 
        WHERE datetime(timestamp) < datetime('now', '-' || ? || ' days')
    ''', (days,))
    
    conn.commit()
    conn.close()
