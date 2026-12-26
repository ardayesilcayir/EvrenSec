from fastapi import FastAPI
from pydantic import BaseModel
import re
import os
from dotenv import load_dotenv
from transformers import pipeline
# BURASI ÇOK ÖNEMLİ: database.py'den fonksiyonları çekiyoruz
from database import create_table, save_log

# .env dosyasını yükle (HF_TOKEN için)
load_dotenv()

# Uygulamayı başlat
app = FastAPI()

# 1. Veritabanını başlat (Tablo yoksa oluşturur)
create_table()

# 2. NLP Modeli Hazırlığı
try:
    # Modelin yüklenme süreci biraz uzun sürebilir, bekleyin
    security_detector = pipeline("text-classification", model="bert-base-uncased")
    print("✅ NLP Modeli başarıyla yüklendi.")
except Exception as e:
    print(f"⚠️ NLP Modeli yüklenemedi: {e}")
    security_detector = None

# 3. Kural Tabanlı Güvenlik Fonksiyonu (Regex)
def rule_based_detection(text: str):
    # XSS paternleri
    xss_patterns = [r"<script.*?>", r"javascript:", r"onerror=", r"onload="]
    for pattern in xss_patterns:
        if re.search(pattern, text, re.IGNORECASE):
            return "XSS Attack Detected!", "Critical"

    # SQL Injection paternleri
    sql_patterns = [r"SELECT .* FROM", r"UNION SELECT", r"DROP TABLE", r"OR '1'='1'", r"--"]
    for pattern in sql_patterns:
        if re.search(pattern, text, re.IGNORECASE):
            return "SQL Injection Attempt!", "Critical"

    return None, "Low"

# 4. Veri Modeli
class InputData(BaseModel):
    text: str

# --- API ENDPOINTLERI ---

@app.post("/detect")
async def detect(data: InputData):
    """Hem kural tabanlı hem de AI tabanlı güvenlik analizi yapar."""
    
    # ADIM 1: Kural Tabanlı Kontrol (Hızlı ve Garantici)
    risk_name, severity = rule_based_detection(data.text)
    
    if risk_name:
        # Riski veritabanına kaydet
        save_log(data.text, "Rule-Based Engine", risk_name, severity)
        return {
            "source": "Rule-Based Engine",
            "risk": risk_name,
            "severity": severity,
            "details": "Tehdit desen eşleşmesi ile bulundu."
        }

    # ADIM 2: Eğer kural bulamadıysa NLP Modeline danış
    if security_detector:
        nlp_result = security_detector(data.text)[0]
        confidence = nlp_result['score']
        risk_label = nlp_result['label']
        
        # Riski veritabanına kaydet
        save_log(data.text, "AI-NLP Engine", risk_label, "Medium", confidence)
        
        return {
            "source": "AI-NLP Engine",
            "risk": risk_label,
            "confidence": round(confidence, 4),
            "severity": "Medium (Analysis Required)"
        }
    else:
        return {"error": "Detection engines are not ready."}

@app.get("/")
def home():
    return {"status": "EvrenSec Active", "mode": "Hybrid"}