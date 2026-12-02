"""0C 第二輪的檢查：新增外套類別。"""
import service
from config import CATEGORIES
from checklib import check, new_db

db = new_db()

check("0C-r2 類別包含外套", "外套" in CATEGORIES, True)

check("0C-r2 外套可以登記", service.report_found(db, "外套", "教室")["ok"], True)

rows = service.stats(db)["data"]["rows"]
check("0C-r2 統計包含外套", any(row["類別"] == "外套" for row in rows), True)
