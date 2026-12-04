
import sqlite3
from pathlib import Path

# 設定資料庫路徑
db_path = Path(__file__).resolve().parent / "smarthydroponics.db"

# 建立資料庫連線
conn = sqlite3.connect(db_path)

# 建立游標
cursor = conn.cursor()

# 建立感測器資料表
cursor.execute("""
    CREATE TABLE IF NOT EXISTS sensor_data (
        id INTEGER PRIMARY KEY,
        temperature REAL,
        humidity REAL,
        created_at TEXT DEFAULT CURRENT_TIMESTAMP
    )
""")

# 提交交易
conn.commit()

print("資料庫連接成功！")
print("sensor_data 資料表建立完成！")

# 關閉資料庫連線
conn.close()
