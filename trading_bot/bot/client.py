import os
from binance.client import Client
from dotenv import load_dotenv
from .logging_config import setup_logger

load_dotenv()
logger = setup_logger()

class BinanceFuturesClient:
    def __init__(self):
        api_key = os.getenv("BINANCE_API_KEY")
        api_secret = os.getenv("BINANCE_API_SECRET")

        self.client = Client(api_key, api_secret, testnet=True)

    def place_order(self, params):
        try:
            logger.info(f"Placing order: {params}")
            response = self.client.futures_create_order(**params)
            logger.info(f"Order response: {response}")
            return response
        except Exception as e:
            logger.error(f"API Error: {str(e)}")
            raise