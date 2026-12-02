"""0B 第二輪的檢查：新增錢包類別。"""
import service
from config import CATEGORIES
from checklib import check, new_db

db = new_db()

check("0B-r2 類別包含錢包", "錢包" in CATEGORIES, True)

check("0B-r2 錢包可以登記", service.report_found(db, "錢包", "教室")["ok"], True)

rows = service.stats(db)["data"]["rows"]
check("0B-r2 統計包含錢包", any(row["類別"] == "錢包" for row in rows), True)
