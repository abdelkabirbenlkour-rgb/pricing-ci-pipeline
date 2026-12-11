
import pytest
from app.pricing import apply_discount


def test_apply_discount():
    assert apply_discount(100, 20) == 80.0


def test_zero_discount():
    assert apply_discount(100, 0) == 100.0


def test_full_discount():
    assert apply_discount(100, 100) == 0.0


def test_invalid_discount():
    with pytest.raises(ValueError):
        apply_discount(100, 150)
