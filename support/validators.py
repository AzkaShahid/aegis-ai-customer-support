import math


def validate_amount(amount):
    try:
        amount = float(amount)

        if not math.isfinite(amount) or amount <= 0:
            raise ValueError("Amount must be positive and finite")

        return amount

    except (ValueError, TypeError) as error:
        print("Invalid amount:", error)
        return None