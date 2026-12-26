def calculate_total(order):
    """Calculate total price from an order."""

    if not isinstance(order, dict):
        raise TypeError("Input must be a dictionary")

    return order["price"] * order["quantity"]


print("Total price is", calculate_total({"price": 1000, "quantity": 3}))