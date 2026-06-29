import pytest
from seasons import minutes_to_words


def test_minutes_to_words():
    assert minutes_to_words(525600) == "Five hundred twenty-five thousand, six hundred minutes"

    assert minutes_to_words(1051200) == "One million, fifty-one thousand, two hundred minutes"

    assert minutes_to_words(800) == "Eight hundred minutes"