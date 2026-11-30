
import sqlite3
from pathlib import Path

db_path = Path(__file__).resolve().parent / "smarthydroponics.db"

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

cursor.execute("SELECT * FROM sensor_data")

rows = cursor.fetchall()

# 逐筆顯示感測器資料
for row in rows:
    print(f"資料編號：{row[0]}")
    print(f"水溫：{row[1]} °C")
    print(f"空氣濕度：{row[2]} %")
    print(f"記錄時間：{row[3]}")
    print("--------------------")

print(f"總資料筆數：{len(rows)}")

conn.close()

