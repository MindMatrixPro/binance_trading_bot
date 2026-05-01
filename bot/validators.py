# All input checks live here so cli.py stays clean

VALID_SIDES = ["BUY", "SELL"]
VALID_ORDER_TYPES = ["MARKET", "LIMIT"]

def validate_inputs(symbol, side, order_type, quantity, price):

    # Symbol check
    if not symbol or len(symbol.strip()) == 0:
        raise ValueError("Symbol cannot be empty. Example: BTCUSDT")

    # Side must be BUY or SELL, nothing else
    if side.upper() not in VALID_SIDES:
        raise ValueError(f"Invalid side '{side}'. Use BUY or SELL.")

    # Only MARKET and LIMIT are supported right now
    if order_type.upper() not in VALID_ORDER_TYPES:
        raise ValueError(f"Invalid order type '{order_type}'. Use MARKET or LIMIT.")

    # Quantity has to be a real positive number
    try:
        qty = float(quantity)
        if qty <= 0:
            raise ValueError("Quantity must be greater than 0.")
    except TypeError:
        raise ValueError("Quantity is missing or not a valid number.")

    # Price is only needed for LIMIT orders
    if order_type.upper() == "LIMIT":
        if price is None:
            raise ValueError("Price is required for LIMIT orders.")
        try:
            p = float(price)
            if p <= 0:
                raise ValueError("Price must be greater than 0.")
        except TypeError:
            raise ValueError("Price is not a valid number.")