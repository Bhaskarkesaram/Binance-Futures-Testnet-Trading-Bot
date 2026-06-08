from dotenv import load_dotenv
from binance.client import Client
import os

load_dotenv()


class BinanceClient:

    def __init__(self):

        api_key = os.getenv(
            "BINANCE_API_KEY"
        )

        secret_key = os.getenv(
            "BINANCE_SECRET_KEY"
        )

        self.client = Client(
            api_key,
            secret_key
        )

        self.client.FUTURES_URL = (
            "https://testnet.binancefuture.com/fapi"
        )

    def create_market_order(
        self,
        symbol,
        side,
        quantity
    ):

        return self.client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )

    def create_limit_order(
        self,
        symbol,
        side,
        quantity,
        price
    ):

        return self.client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            quantity=quantity,
            price=price,
            timeInForce="GTC"
        )

    def get_order(
        self,
        symbol,
        order_id
    ):

        return self.client.futures_get_order(
            symbol=symbol,
            orderId=order_id
        )