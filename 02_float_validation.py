def calculate_discount(price, discount_percent):
    """Calculate selling price after discount."""

    if not isinstance(price, float) or not isinstance(discount_percent, float):
        raise TypeError("Both inputs must be float values")

    discount = price * discount_percent / 100
    return price - discount


# Valid inputs
print("Selling price is", calculate_discount(2000.0, 20.0))