import sqlite3
from datetime import datetime

# Veritabanı bağlantısı
conn = sqlite3.connect("security_logs.db")
cursor = conn.cursor()

# Tabloyu kontrol et
cursor.execute("SELECT * FROM logs")
rows = cursor.fetchall()

# Verileri yazdır
print("=== Security Logs ===")
for row in rows:
    print(f"ID: {row[0]} | Text: {row[1]} | Source: {row[2]} | Risk: {row[3]} | Severity: {row[4]} | Confidence: {row[5]} | Timestamp: {row[6]}")

# Bağlantıyı kapat
conn.close()