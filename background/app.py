
import sqlite3
from flask import Flask, jsonify
from flask_cors import CORS
from database.latest_data import get_latest_data

app = Flask(__name__)

# 允許前端跨來源存取資料
CORS(app)


@app.route('/api/data', methods=['GET'])
def get_data():

    try:
        # 查詢最新一筆感測器資料
        data = get_latest_data()

        # 判斷是否有資料
        if data is None:
            return jsonify({
                "message": "目前沒有感測器資料"
            }), 404

        # 成功回傳資料
        return jsonify(data), 200

    except sqlite3.Error:
        # 將詳細錯誤記錄在後端
        app.logger.exception("資料庫查詢失敗")

        # 回傳錯誤訊息給前端
        return jsonify({
            "message": "資料庫查詢失敗"
        }), 500


if __name__ == '__main__':
    app.run(port=8080)
