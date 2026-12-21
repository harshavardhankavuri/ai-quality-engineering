"""Week 2 assignment: order calculator.

Run it from the python-foundations folder:
    python week02_data_types/order_calculator.py
"""
import math

# TODO 1: read item, quantity, unit price, discount % and tax % with input().
item = input('Enter Item: ')
quantity = input('Enter Quantity:')
unit_price = input('Enter unit price:')
discount = input('Enter discount:')
tax = input('Enter tax:')
# TODO 2: convert each value to a suitable type. Which should be int? float? str?
quantity = int(quantity)
unit_price = float(unit_price)
discount = float(discount)
tax = float(tax)
# TODO 3: calculate subtotal, discount, tax and total (discount comes before tax).
subtotal = quantity * unit_price;
discount = subtotal * (discount/100)
tax = (subtotal - discount) * (tax/100)
# TODO 4: display every value with readable formatting.
print(f"Item: {item} Quantity: {quantity} Unit Price: {unit_price} Discount:{discount:.2f} Tax:{tax} Sub Total: {subtotal}")
# TODO 5: try at least 8 inputs and record them in notes.md.
