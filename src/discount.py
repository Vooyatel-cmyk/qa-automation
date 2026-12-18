def apply_discount(price, percent):
    if price <= 0:
        raise ValueError("price must be positive")
    elif percent < 0 or percent > 100:
        raise ValueError("percent must be between 0 and 100")
    else:
        return round(price - price * percent / 100, 2)