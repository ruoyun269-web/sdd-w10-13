"""0B 負責：商業規則層（service.py）的測試。

上面兩個是老師的範例；請在「第一輪」「第二輪」下面加上你的測試。
提示：service 的每個函式都回傳 {"ok": ..., "message": ..., "data": ...}，大多只要檢查 ["ok"]。
"""
import pytest

import service


# ---------------- 範例（老師提供）----------------
def test_report_found_normal(db):
    assert service.report_found(db, "雨傘", "圖書館")["ok"] is True


@pytest.mark.parametrize("item_id, claimer, expected_ok", [
    (1, "王小明", True),      # 正常：認領 1 號
    (99, "王小明", False),    # 錯誤：沒有 99 號
])
def test_claim(sample_db, item_id, claimer, expected_ok):
    assert service.claim(sample_db, item_id, claimer)["ok"] is expected_ok


# ---------------- 第一輪：請從這裡開始加 ----------------

def test_claim_limit(sample_db):
    assert service.claim(sample_db, 1, "王小明")["ok"] is True
    assert service.claim(sample_db, 2, "王小明")["ok"] is True
    assert service.claim(sample_db, 3, "王小明")["ok"] is False


def test_report_found_description_too_long(db):
    result = service.report_found(db, "雨傘", "圖書館", "測" * 51)
    assert result["ok"] is False


def test_report_found_invalid_location(db):
    result = service.report_found(db, "雨傘", "不存在的地點")
    assert result["ok"] is False

# ---------------- 第二輪：邊界與錯誤情況 ----------------
def test_report_found_description_boundary(db):
    result = service.report_found(db, "雨傘", "圖書館", "測" * 50)
    assert result["ok"] is True


def test_report_found_invalid_category(db):
    result = service.report_found(db, "不存在的類別", "圖書館")
    assert result["ok"] is False


@pytest.mark.parametrize("claimer", ["", "   ", None])
def test_claim_invalid_claimer(sample_db, claimer):
    result = service.claim(sample_db, 1, claimer)
    assert result["ok"] is False


def test_claim_missing_item_id(sample_db):
    result = service.claim(sample_db, None, "王小明")
    assert result["ok"] is False


def test_claim_already_claimed(sample_db):
    assert service.claim(sample_db, 1, "王小明")["ok"] is True
    assert service.claim(sample_db, 1, "李小華")["ok"] is False


def test_search_without_conditions(sample_db):
    result = service.search(sample_db)
    assert result["ok"] is False


def test_search_no_match(sample_db):
    result = service.search(sample_db, category="不存在的類別")
    assert result["ok"] is True
    assert result["data"]["items"] == []

# ---------------- W12 第一輪 ----------------
def test_w12_count_waiting(sample_db):
    assert service.count_waiting(sample_db) == 3

# ---------------- W12 第二輪 ----------------
@pytest.mark.parametrize("claim_ids, expected", [
    ([], 3),
    ([1], 2),
    ([1, 2], 1),
])
def test_w12_count_waiting_after_claims(sample_db, claim_ids, expected):
    for item_id in claim_ids:
        service.claim(sample_db, item_id, "小明")
    assert service.count_waiting(sample_db) == expected
