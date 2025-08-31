from __future__ import annotations
from dataclasses import dataclass
from typing import Iterable

@dataclass(frozen=True)
class LineItem:
    sku: str
    qty: int
    unit_price: float

    def subtotal(self) -> float:
        if self.qty < 0:
            raise ValueError("qty must be >= 0")
        if self.unit_price < 0:
            raise ValueError("unit_price must be >= 0")
        return self.qty * self.unit_price

class OrderCalculator:
    """Compute order totals with tax and discounts."""

    def total(self, items: Iterable[LineItem]) -> float:
        total = sum(i.subtotal() for i in items)
        return round(total, 2)

    def total_with_tax(self, items: Iterable[LineItem], tax_rate: float) -> float:
        """
        tax_rate is expressed as a fraction (e.g., 0.19 for 19%).
        """
        if tax_rate < 0:
            raise ValueError("tax_rate must be >= 0")
        base = self.total(items)
        return round(base * (1 + tax_rate), 2)

    def total_with_discount(self, items: Iterable[LineItem], discount: float) -> float:
        """
        discount is absolute value (not percent). It cannot exceed the base total.
        """
        if discount < 0:
            raise ValueError("discount must be >= 0")
        base = self.total(items)
        if discount > base:
            raise ValueError("discount cannot exceed base total")
        return round(base - discount, 2)
