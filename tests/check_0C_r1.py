"""0C 第一輪的檢查：網頁使用說明。"""
from pathlib import Path
from checklib import check

source = (Path(__file__).resolve().parents[1] / "ui.py").read_text(encoding="utf-8")

check("0C-r1 包含使用說明", "使用說明" in source, True)
check("0C-r1 包含登記失物說明", "登記失物" in source, True)
check("0C-r1 包含認領失物說明", "認領失物" in source, True)
check("0C-r1 包含查看統計說明", "查看統計" in source, True)
