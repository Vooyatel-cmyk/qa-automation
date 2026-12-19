def assert_status(responce, expected):
    assert responce.status_code == expected, (f"ожидали {expected}, получили {responce.status_code}: {responce.text}")