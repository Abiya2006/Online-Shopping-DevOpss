
from app import calculate_total, apply_discount

def test_calculate_total():
    assert calculate_total(500, 2) == 1000

def test_apply_discount():
    assert apply_discount(1000, 10) == 900

def test_zero_quantity():
    assert calculate_total(500, 0) == 0
