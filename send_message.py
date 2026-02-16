import requests

TOKEN = "8133332696:AAH3_x4FYeHQ0ViUm0VtBlk_nkhO1mE2HPs"
CHAT_ID = "7225412483"

message = """
📘 Günlük Akademik Kontrol

Bugün ne yaptın?
– Zorlandığın Soru-Konular Var mıydı? varsa neydi?
– Hangi Dersler Vardı?
– Nasılsın?

Cevap vermeden günü kapatma.
"""

url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
requests.post(url, data={
    "chat_id": CHAT_ID,
    "text": message
})
