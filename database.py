import sqlite3
from datetime import datetime

def create_table():
    """Veritabanı ve tabloyu oluşturur."""
    try:
        conn = sqlite3.connect("security_logs.db")
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                text TEXT,
                source TEXT,
                risk TEXT,
                severity TEXT,
                confidence REAL,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.commit()
        conn.close()
        print("✅ Veritabanı ve tablo hazır.")
    except Exception as e:
        print(f"❌ Veritabanı oluşturulurken hata: {e}")

def save_log(text, source, risk, severity, confidence=None):
    """Tespit edilen riski veritabanına kaydeder."""
    try:
        conn = sqlite3.connect("security_logs.db")
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO logs (text, source, risk, severity, confidence) 
            VALUES (?, ?, ?, ?, ?)
        """, (text, source, risk, severity, confidence))
        conn.commit()
        conn.close()
    except Exception as e:
        print(f"❌ Log kaydedilirken hata: {e}")