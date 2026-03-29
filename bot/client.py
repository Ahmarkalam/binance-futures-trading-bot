from binance.client import Client
import os
from dotenv import load_dotenv

load_dotenv()

def get_client():
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")

    # Important: testnet=True use karo
    client = Client(api_key, api_secret, testnet=True)

    # Futures testnet endpoint
    client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

    return client