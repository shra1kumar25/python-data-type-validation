def check_value(value):
    """Check whether the value is None."""

    if not isinstance(value, type(None)):
        raise TypeError("Input must be None")

    return "Value is None"


print(check_value(None))