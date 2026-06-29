import pytest
from working import convert
def test_invalid_input():
    with pytest.raises(ValueError):
        convert("13:00 PM to 5:00 PM")

    with pytest.raises(ValueError):
        convert("9:60 AM to 5:00 PM")

    with pytest.raises(ValueError):
        convert("9 AM - 5 PM")
def test_valid_input():
    assert convert("1:00 PM to 5:00 PM") == "13:00 to 17:00"
    assert convert("2:00 AM to 3 PM") == "02:00 to 15:00"
    assert convert("9 PM to 5 AM") == "21:00 to 05:00"

def test_edge_cases():
    assert convert("11 PM to 12:00 PM") == "23:00 to 12:00"
    assert convert("12:00 AM to 12 PM") == "00:00 to 00:00"


# before ai help