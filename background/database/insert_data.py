
import sqlite3
from pathlib import Path

db_path = Path(__file__).resolve().parent / "smarthydroponics.db"

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# 模擬感測器資料
temperature = 25.5
humidity = 72.3

# 將資料寫入資料庫
cursor.execute("""
    INSERT INTO sensor_data (temperature, humidity)
    VALUES (?, ?)
""", (temperature, humidity))

conn.commit()

print("感測器資料新增成功！")
print(f"資料編號：{cursor.lastrowid}")

conn.close()
