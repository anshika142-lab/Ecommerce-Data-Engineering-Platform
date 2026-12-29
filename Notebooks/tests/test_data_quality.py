from src.data_quality import (
    check_record_count,
    check_duplicates,
    check_nulls,
    check_schema
)


def test_record_count():
    assert check_record_count(100, 100)
    assert not check_record_count(90, 100)


def test_duplicates():
    assert check_duplicates(0)
    assert not check_duplicates(2)


def test_nulls():
    assert check_nulls(0)
    assert not check_nulls(5)


def test_schema():
    expected = ["order_id", "user_id", "product_id"]
    actual = ["order_id", "user_id", "product_id"]

    assert check_schema(actual, expected)
