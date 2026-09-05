from monitor import check_disk_usage, check_ram_usage, check_cpu_usage

def test_check_disk_usage_returns_valid_percent():
    result = check_disk_usage()
    assert isinstance(result, float)
    assert 0 <= result <= 100

def test_check_ram_usage_returns_valid_percent():
    result = check_ram_usage()
    assert isinstance(result, float)
    assert 0 <= result <= 100

def test_check_cpu_usage_returns_valid_percent():
    result = check_cpu_usage()
    assert isinstance(result, float)
    assert 0 <= result <= 100
