from binance.client import Client
import os
from dotenv import load_dotenv

# Load API keys from .env file
load_dotenv()

api_key = os.getenv("API_KEY")
api_secret = os.getenv("API_SECRET")

# Create client
client = Client(api_key, api_secret)

# Use Binance Futures Testnet
client.FUTURES_URL = 'https://testnet.binancefuture.com'

# Function to place order
def place_order(symbol, side, quantity, order_type="MARKET"):
    try:
        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type=order_type,
            quantity=quantity
        )
        return order
    except Exception as e:
        return {"error": str(e)}