import streamlit as st
from bot.orders import OrderManager
from bot.validators import *
from bot.logging_config import setup_logger

logger = setup_logger()

st.set_page_config(page_title="Binance Futures Testnet Bot")

st.title("📈 Binance Futures Testnet Trading Bot")

symbol = st.text_input("Symbol", value="BTCUSDT")
side = st.selectbox("Side", ["BUY", "SELL"])
order_type = st.selectbox("Order Type", ["MARKET", "LIMIT"])
quantity = st.text_input("Quantity", value="0.001")

price = None
if order_type == "LIMIT":
    price = st.text_input("Price")

if st.button("Place Order"):

    try:
        symbol = validate_symbol(symbol)
        side = validate_side(side)
        order_type = validate_type(order_type)
        quantity = validate_quantity(quantity)
        price = validate_price(price, order_type)

        st.subheader("Order Request Summary")
        st.write(f"Symbol: {symbol}")
        st.write(f"Side: {side}")
        st.write(f"Type: {order_type}")
        st.write(f"Quantity: {quantity}")
        if order_type == "LIMIT":
            st.write(f"Price: {price}")

        manager = OrderManager()
        response = manager.create_order(
            symbol, side, order_type, quantity, price
        )

        st.success("Order placed successfully!")

        st.subheader("Order Response")
        st.write("Order ID:", response.get("orderId"))
        st.write("Status:", response.get("status"))
        st.write("Executed Qty:", response.get("executedQty"))
        st.write("Avg Price:", response.get("avgPrice"))

    except Exception as e:
        st.error(f"Error: {str(e)}")
        logger.error(str(e))