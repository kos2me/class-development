from typing import Tuple

class CoffeeOrder:
    BASE_PRICES = {
        "espresso": 200,
        "americano": 250,
        "latte": 300,
        "cappuccino": 320,
    }

    SIZE_MULTIPLIERS = {
        "small": 1.0,
        "medium": 1.2,
        "large": 1.4,
    }

    MILK_PRICES = {
        "none": 0,
        "whole": 30,
        "skim": 30,
        "oat": 60,
        "soy": 50,
    }

    SYRUP_PRICE = 40
    ICED_MULTIPLIER = 1.2

    MAX_SYRUPS = 4
    MAX_SUGAR = 5

    def __init__(self, base: str, size: str, milk: str = "none", syrups: Tuple[str, ...] = (), sugar: int = 0, iced: bool = False,) -> None:
        
        if base not in self.BASE_PRICES:
            raise ValueError("Invalid or empty base")

        if size not in self.SIZE_MULTIPLIERS:
            raise ValueError("Invalid or empty size")

        if milk not in self.MILK_PRICES:
            raise ValueError("Invalid milk type")

        if len(syrups) > self.MAX_SYRUPS:
            raise ValueError("Too many syrups")

        if not (0 <= sugar <= self.MAX_SUGAR):
            raise ValueError("Sugar out of range")

        self.base: str = base
        self.size: str = size
        self.milk: str = milk
        self.syrups: Tuple[str, ...] = tuple(syrups)
        self.sugar: int = sugar
        self.iced: bool = iced

        self.price: float = self._calculate_price()
        self.description: str = self._build_description()

    def _calculate_price(self) -> float:
        price = self.BASE_PRICES[self.base]

        price *= self.SIZE_MULTIPLIERS[self.size]

        price += self.MILK_PRICES[self.milk]

        price += len(self.syrups) * self.SYRUP_PRICE

        if self.iced:
            price *= self.ICED_MULTIPLIER

        return round(price, 2)

    def _build_description(self) -> str:
        parts = [f"{self.size} {self.base}"]

        if self.milk != "none":
            parts.append(f"with {self.milk} milk")

        if self.syrups:
            syrup_list = ", ".join(self.syrups)
            parts.append(f"+{syrup_list}")

        if self.iced:
            parts.append("(iced)")

        if self.sugar > 0:
            parts.append(f"{self.sugar} tsp sugar")

        return " ".join(parts)

    def __str__(self) -> str:
        if self.description:
            return self.description
        return f"{self.base} ({self.price})"

if __name__ == "__main__":
    order = CoffeeOrder(
        base="latte",
        size="large",
        milk="oat",
        syrups=("vanilla", "caramel"),
        sugar=2,
        iced=True,
    )

    print("Описание:", order)
    print("Цена:", order.price)

    assert order.price > 0
    assert isinstance(order.syrups, tuple)
    assert order.milk == "oat"
    assert order.sugar == 2