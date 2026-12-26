def calculate_discount(price: int, discount_percent: int) -> float:
    """
    This function accepts two integer values, validates their data types,
    calculates the discount, and returns the final selling price.
    """

    if (
        isinstance(price, int)
        and not isinstance(price, bool)
        and isinstance(discount_percent, int)
        and not isinstance(discount_percent, bool)
    ):

        if discount_percent < 0 or discount_percent > 100:
            raise ValueError("Discount must be between 0 and 100")

        return price * (1 - discount_percent / 100)

    raise TypeError("Both inputs must be integers")


# Example 1: Valid inputs
selling_price = calculate_discount(2000, 20)
print(f"Example 1 - Selling price is {selling_price}")


# Example 2: Invalid input
try:
    selling_price = calculate_discount(2000, "20")
    print(selling_price)
except TypeError as error:
    print(f"Example 2 - Error: {error}")