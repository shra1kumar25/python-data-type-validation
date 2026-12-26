def calculate_total(prices):
    """Calculate the total price of products."""

    if not isinstance(prices, list):
        raise TypeError("Input must be a list")

    return sum(prices)


print("Total price is", calculate_total([3000, 2000, 3000]))