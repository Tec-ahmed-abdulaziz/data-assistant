import pytest
from usage import summarize


def test_basic_calculattion():
    result = summarize(100, 40, 10)
    assert result['percent'] == 40
    assert result['remaining'] == 60
    assert result['per_day'] == 6



def test_zero_days_raises_error():
    with pytest.raises(ValueError):
        summarize(100,40,0)
