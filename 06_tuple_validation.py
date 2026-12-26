def calculate_total(prices):
    """Calculate the total price of products."""

    if not isinstance(prices, tuple):
        raise TypeError("Input must be a tuple")

    return sum(prices)


print("Total price is", calculate_total((3500, 2000, 3000)))