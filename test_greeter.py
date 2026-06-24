"""Tests for greeter.py"""

import pytest
from greeter import greet


def test_greet_returns_message():
    assert greet("Alice") == "Hello, Alice! Welcome aboard."


def test_greet_different_names():
    assert greet("Bob") == "Hello, Bob! Welcome aboard."


def test_greet_empty_name_raises():
    with pytest.raises(ValueError):
        greet("   ")
