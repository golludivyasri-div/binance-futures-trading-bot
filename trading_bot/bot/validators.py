def validate_symbol(symbol):
    if not symbol.endswith("USDT"):
        raise ValueError("Symbol must end with USDT")
    return symbol.upper()

def validate_side(side):
    if side not in ["BUY", "SELL"]:
        raise ValueError("Invalid side")
    return side

def validate_type(order_type):
    if order_type not in ["MARKET", "LIMIT"]:
        raise ValueError("Invalid order type")
    return order_type

def validate_quantity(qty):
    qty = float(qty)
    if qty <= 0:
        raise ValueError("Quantity must be positive")
    return qty

def validate_price(price, order_type):
    if order_type == "LIMIT":
        if price is None:
            raise ValueError("Price required for LIMIT")
        price = float(price)
        if price <= 0:
            raise ValueError("Invalid price")
        return price
    return None