from .client import BinanceFuturesClient

class OrderManager:
    def __init__(self):
        self.client = BinanceFuturesClient()

    def create_order(self, symbol, side, order_type, quantity, price=None):
        params = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity
        }

        if order_type == "LIMIT":
            params["price"] = price
            params["timeInForce"] = "GTC"

        return self.client.place_order(params)