def calculate_discount(price, discount_percent):
    """Calculate selling price after discount."""

    if not isinstance(price, str) or not isinstance(discount_percent, str):
        raise TypeError("Both inputs must be strings")

    price = float(price)
    discount_percent = float(discount_percent)

    discount = price * discount_percent / 100
    return price - discount


# Valid inputs
print("Selling price is", calculate_discount("1000", "20"))