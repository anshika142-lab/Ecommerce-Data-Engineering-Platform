def check_record_count(actual_count, expected_count):
    return actual_count == expected_count


def check_duplicates(duplicate_count):
    return duplicate_count == 0


def check_nulls(null_count):
    return null_count == 0


def check_schema(actual_columns, expected_columns):
    return set(actual_columns) == set(expected_columns)
