
import unittest
import sqlite3
from unittest.mock import patch
from app import app


class TestAPI(unittest.TestCase):

    def setUp(self):
        self.client = app.test_client()

    
    # TC001：模擬正常資料查詢
    def test_normal_data(self):

        mock_data = {
            "id": 1,
            "temperature": 25.5,
            "humidity": 72.3,
            "created_at": "2026-12-04 12:00:00"
        }

        with patch(
            'app.get_latest_data',
            return_value=mock_data
        ):
            response = self.client.get('/api/data')

            self.assertEqual(response.status_code, 200)
            self.assertEqual(response.get_json(), mock_data)


    # TC002：模擬沒有資料
    def test_no_data(self):
        with patch('app.get_latest_data', return_value=None):

            response = self.client.get('/api/data')

            self.assertEqual(response.status_code, 404)
            self.assertEqual(
                response.get_json()["message"],
                "目前沒有感測器資料"
            )

    # TC003：模擬資料庫異常
    def test_database_error(self):
        with patch(
            'app.get_latest_data',
            side_effect=sqlite3.OperationalError("模擬資料庫異常")
        ):

            response = self.client.get('/api/data')

            self.assertEqual(response.status_code, 500)
            self.assertEqual(
                response.get_json()["message"],
                "資料庫查詢失敗"
            )


if __name__ == '__main__':
    unittest.main()
