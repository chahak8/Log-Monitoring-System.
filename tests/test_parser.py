import sys
sys.path.append("src")

from parser import parse_log


def test_normal_log():
    log = "2026-11-24 09:06:10 ERROR Database connection failed"
    result = parse_log(log)

    assert result is not None
    assert result["level"] == "ERROR"


def test_invalid_log():
    log = "ERROR Database failed"
    result = parse_log(log)

    assert result is None


def test_lowercase_severity():
    log = "2026-11-24 09:06:10 error Database connection failed"
    result = parse_log(log)

    assert result["level"] == "ERROR"


def test_unknown_severity():
    log = "2026-11-24 09:06:10 banana Something happened"
    result = parse_log(log)

    assert result["level"] == "UNKNOWN"


def test_iso_timestamp():
    log = "2026-11-24T09:06:10 ERROR Database connection failed"
    result = parse_log(log)

    assert result is not None


def test_invalid_timestamp():
    log = "2026-99-99 29:85:90 ERROR Something happened"
    result = parse_log(log)

    assert result is None