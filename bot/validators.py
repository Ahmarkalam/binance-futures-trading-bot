def validate_order(symbol, side, order_type, quantity, price):
    side = side.upper()
    order_type = order_type.upper()

    if side not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL")

    if order_type not in ["MARKET", "LIMIT", "STOP"]:
        raise ValueError("Order type must be MARKET, LIMIT, or STOP")

    if float(quantity) <= 0:
        raise ValueError("Quantity must be positive")

    if order_type in ["LIMIT", "STOP"] and price is None:
        raise ValueError("Price is required for LIMIT and STOP orders")

    return True