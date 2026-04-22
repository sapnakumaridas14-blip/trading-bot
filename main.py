from client import place_order
from validators import validate_input
from logger import log_info, log_error

symbol = input("Enter symbol (e.g., BTCUSDT): ").strip().upper()
side = input("BUY or SELL: ").strip().upper()
quantity = float(input("Quantity: "))

if validate_input(symbol, side, quantity):
    result = place_order(symbol, side, quantity)

    if "error" in result:
        print("Error:", result["error"])
        log_error(result["error"])
    else:
        print("Order placed successfully!")
        print(result)
        log_info(f"Order success: {result}")
else:
    print("Invalid input")
    log_error("Invalid user input")