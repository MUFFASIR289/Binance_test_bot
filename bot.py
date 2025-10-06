from binance.client import Client
from config import API_KEY, API_SECRET, USE_TESTNET
from logger import get_logger

logger = get_logger()

class SpotBot:
    def __init__(self):
        self.client = Client(API_KEY, API_SECRET)
        if USE_TESTNET:
            self.client.API_URL = "https://testnet.binance.vision/api"

    def market_order(self, symbol: str, side: str, quantity: float):
        logger.info(f"Placing {side} order for {quantity} {symbol}")
        try:
            order = self.client.create_order(
                symbol=symbol,
                side=side.upper(),
                type="MARKET",
                quantity=quantity
            )
            logger.info(f"Order placed: {order}")
            return order
        except Exception as e:
            logger.error(f"Error placing order: {e}")
            raise