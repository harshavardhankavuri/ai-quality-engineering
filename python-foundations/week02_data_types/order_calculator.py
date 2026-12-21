"""Calculate an order total with discount applied before tax.

Run from the python-foundations folder:
    python week02_data_types/order_calculator.py
"""
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP


def calculate_total(quantity, unit_price, discount_percent, tax_percent):
    """Return the order total rounded to two decimal places."""
    subtotal = quantity * unit_price
    discounted = subtotal * (Decimal("1") - discount_percent / Decimal("100"))
    total = discounted * (Decimal("1") + tax_percent / Decimal("100"))
    return total.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def main():
    item = input("Item: ").strip()
    try:
        quantity = int(input("Quantity: ").strip())
        unit_price = Decimal(input("Unit price: ").strip())
        discount_percent = Decimal(input("Discount (%): ").strip())
        tax_percent = Decimal(input("Tax (%): ").strip())
    except (ValueError, InvalidOperation):
        print("Please enter a whole number for quantity and valid numbers for price and percentages.")
        return

    if quantity < 0 or unit_price < 0 or not Decimal("0") <= discount_percent <= Decimal("100") or tax_percent < 0:
        print("Quantity, price and tax must be non-negative; discount must be between 0 and 100.")
        return

    subtotal = Decimal(quantity) * unit_price
    discount_amount = subtotal * discount_percent / Decimal("100")
    tax_amount = (subtotal - discount_amount) * tax_percent / Decimal("100")
    total = calculate_total(quantity, unit_price, discount_percent, tax_percent)

    print(f"Item: {item}")
    print(f"Quantity: {quantity}")
    print(f"Unit price: GBP {unit_price:,.2f}")
    print(f"Subtotal: GBP {subtotal:,.2f}")
    print(f"Discount: GBP {discount_amount:,.2f}")
    print(f"Tax: GBP {tax_amount:,.2f}")
    print(f"Total: GBP {total:,.2f}")


if __name__ == "__main__":
    main()
