import sys
import os
import pytest
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))
from app.order_calc import LineItem, OrderCalculator

def test_lineitem_subtotal_and_validation():
    li = LineItem("ABC", 3, 19.99)
    assert li.subtotal() == pytest.approx(59.97, rel=1e-6)

    with pytest.raises(ValueError):
        LineItem("BAD", -1, 10).subtotal()
    with pytest.raises(ValueError):
        LineItem("BAD", 1, -10).subtotal()

def test_total_and_rounding():
    items = [LineItem("A", 1, 1.005), LineItem("B", 1, 1.005)]
    # 1.005 rounds banker's vs. commercial; we deliberately round at total().
    oc = OrderCalculator()
    assert oc.total(items) == 2.01

def test_total_with_tax():
    items = [LineItem("A", 2, 10), LineItem("B", 1, 5)]
    oc = OrderCalculator()
    assert oc.total_with_tax(items, 0.19) == 29.75  # base=25.00, tax=4.75

def test_total_with_tax_validation():
    oc = OrderCalculator()
    with pytest.raises(ValueError):
        oc.total_with_tax([], -0.01)

def test_total_with_discount():
    items = [LineItem("A", 1, 20)]
    oc = OrderCalculator()
    assert oc.total_with_discount(items, 5) == 15.00

def test_total_with_discount_validation():
    items = [LineItem("A", 1, 10)]
    oc = OrderCalculator()
    with pytest.raises(ValueError):
        oc.total_with_discount(items, -1)
    with pytest.raises(ValueError):
        oc.total_with_discount(items, 11)
