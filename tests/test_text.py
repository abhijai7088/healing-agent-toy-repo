import pytest
from app.text import normalize_whitespace

def test_normalize_whitespace_basic():
    assert normalize_whitespace("hello   world") == "hello world"

def test_normalize_whitespace_trim():
    assert normalize_whitespace("  hello   world  ") == "hello world"

def test_normalize_whitespace_none():
    with pytest.raises(TypeError):
        normalize_whitespace(None)
