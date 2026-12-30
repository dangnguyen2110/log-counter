from main import count_logs
import pytest

@pytest.mark.parametrize("sample_logs, expected", [
    (["INFO", "ERROR", "INFO"], {
        "INFO": 2,
        "WARN": 0,
        "ERROR": 1,
        "INVALID": 0
    }),
    ([], {
        "INFO": 0,
        "WARN": 0,
        "ERROR": 0,
        "INVALID": 0
    }),
    (["HELLO", "ABC", "XYZ"], {
        "INFO": 0,
        "WARN": 0,
        "ERROR": 0,
        "INVALID": 3
    }),
    (["INFO", "HELLO", "ERROR", "WARN"], {
        "INFO": 1,
        "WARN": 1,
        "ERROR": 1,
        "INVALID": 1
    }),
    ([" INFO ", "ERROR\n", "\tWARN"], {
        "INFO": 1,
        "WARN": 1,
        "ERROR": 1,
        "INVALID": 0
    })
])

def test_count_valid_logs(sample_logs, expected):
    actual = count_logs(sample_logs)
    assert expected == actual
