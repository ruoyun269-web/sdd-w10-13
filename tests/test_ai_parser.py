# ---------------- 第二輪：邊界與錯誤情況 ----------------
@pytest.mark.parametrize("reply, user_text, field, expected", [
    ("", "", "action", "未知"),                     # 空回覆與空輸入
    ("   ", "隨便說說", "action", "未知"),             # 純空白回覆
    ("登記", "在圖書館撿到雨傘", "action", "登記"),     # 欄位不足
    ("認領|未知|未知", "我要認領第abc號", "item_id", None),  # 編號非數字（請依 ai_parser.py 實際回傳調整）
    ("查詢|雨傘|圖書館", "   ", "raw_text", ""),      # 空白 user_text（若無 strip 則改為 "   "）
])
def test_parse_reply_round2_edge_cases(reply, user_text, field, expected):
    assert ai_parser.parse_reply(reply, user_text)[field] == expected
