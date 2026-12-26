def check_discount(is_member):
    """Check whether the customer is eligible for a discount."""

    if not isinstance(is_member, bool):
        raise TypeError("Input must be a boolean")

    if is_member:
        return "Customer is eligible for discount"
    return "Customer is not eligible for discount"


print(check_discount(True))