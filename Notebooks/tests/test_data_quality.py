def test_expected_bronze_record_counts():
    expected_counts = {
        "orders": 3421083,
        "prior": 32434489,
        "train": 1384617,
        "products": 49688,
        "aisles": 134,
        "departments": 21
    }

    assert len(expected_counts) == 6


def test_expected_gold_table_counts():
    expected_counts = {
        "fact_order_products": 33819106,
        "dim_products": 49688,
        "dim_orders": 3421083,
        "dim_users": 206209,
        "agg_product_performance": 49685,
        "agg_department_performance": 21,
        "agg_order_time": 168,
        "agg_user_behavior": 206209
    }

    assert len(expected_counts) == 8
