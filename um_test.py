import pytest

from um import count


def test_case_insensitive():
    assert count("") == 0
    assert count(" UM um UM") == 3
    assert count("uM ") == 1
    assert count("UM Um UM") == 3

def test_substrings():
    assert count("Instrument") == 0
    assert count("album") == 0

def test_case_punctuation():
    assert count("um...") == 1
