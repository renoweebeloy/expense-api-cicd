def calculate_remaining_budget(allowance: float, expenses: list[float]) -> float:
    if allowance < 0:
        raise ValueError("Allowance cannot be negative")
    return round(allowance - sum(expenses), 2)