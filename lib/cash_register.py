#!/usr/bin/env python3


class CashRegister:
    def __init__(self, discount=0):
        # Routed through @discount.setter to validate 0-100 integer
        self.discount = discount
        self.total = 0
        self.items = []
        self.previous_transactions = []

    @property
    def discount(self):
        return self._discount

    @discount.setter
    def discount(self, value):
        if type(value) is int and 0 <= value <= 100:
            self._discount = value
        else:
            print("Not valid discount")

    def add_item(self, item, price, quantity=1):
        # Update running total rounded to 2 decimal places
        self.total = round(self.total + (price * quantity), 2)
        # Append item name once per unit purchased
        self.items.extend([item] * quantity)
        # Record transaction details for potential voiding
        self.previous_transactions.append(
            {"item": item, "price": price, "quantity": quantity}
        )

    def apply_discount(self):
        if self.discount == 0 or not self.previous_transactions:
            print("There is no discount to apply.")
            return

        discount_amount = self.total * (self.discount / 100)
        self.total = round(self.total - discount_amount, 2)

        # Format whole numbers without .0 (e.g., 800 instead of 800.0)
        display_total = int(self.total) if self.total.is_integer() else self.total
        print(f"After the discount, the total comes to ${display_total}.")

    def void_last_transaction(self):
        if not self.previous_transactions:
            print("There is no transaction to void.")
            return

        last_tx = self.previous_transactions.pop()
        self.total = round(self.total - (last_tx["price"] * last_tx["quantity"]), 2)

        # Remove the corresponding quantity of items from the end of self.items
        for _ in range(last_tx["quantity"]):
            if self.items:
                self.items.pop()
