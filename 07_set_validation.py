def calculate_total(prices):
    """Calculate the total price of products."""

    if not isinstance(prices, set):
        raise TypeError("Input must be a set")

    return sum(prices)


print("Total price is", calculate_total({3500, 2000, 3000}))