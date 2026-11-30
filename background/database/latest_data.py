
import sqlite3
from pathlib import Path

# 設定資料庫路徑
db_path = Path(__file__).resolve().parent / "smarthydroponics.db"

# 建立資料庫連線
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# 查詢最新一筆資料
cursor.execute("""
    SELECT * FROM sensor_data
    ORDER BY id DESC
    LIMIT 1
""")

# 取得單筆資料
row = cursor.fetchone()

# 判斷是否有資料
if row is not None:
    print("===== 最新感測器資料 =====")
    print(f"資料編號：{row[0]}")
    print(f"水溫：{row[1]} °C")
    print(f"空氣濕度：{row[2]} %")
    print(f"記錄時間：{row[3]}")
else:
    print("目前沒有感測器資料！")

conn.close()
