def calculate_magnitude(number):
    """Calculate the magnitude of a complex number."""

    if not isinstance(number, complex):
        raise TypeError("Input must be a complex number")

    return abs(number)


print("Magnitude is", calculate_magnitude(3 + 4j))