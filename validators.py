def validate_input(symbol, side, quantity):
    symbol = symbol.strip().upper()
    side = side.strip().upper()

    if not symbol.endswith("USDT"):
        return False

    if side not in ["BUY", "SELL"]:
        return False

    if quantity <= 0:
        return False

    return True