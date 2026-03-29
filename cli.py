import argparse
import logging
from bot.orders import place_order
from bot.validators import validate_order
from bot.logging_config import setup_logger

def main():
    setup_logger()

    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot CLI"
    )

    parser.add_argument("--symbol", type=str, required=True, help="Trading pair e.g. BTCUSDT")
    parser.add_argument("--side", type=str, required=True, help="BUY or SELL")
    parser.add_argument("--type", type=str, required=True, help="MARKET, LIMIT, STOP")
    parser.add_argument("--quantity", type=float, required=True, help="Order quantity")
    parser.add_argument("--price", type=float, required=False, help="Price (required for LIMIT and STOP)")

    args = parser.parse_args()

    try:
        # Validate input
        validate_order(args.symbol, args.side, args.type, args.quantity, args.price)

        print("\n========== Order Request Summary ==========")
        print(f"Symbol     : {args.symbol}")
        print(f"Side       : {args.side}")
        print(f"Order Type : {args.type}")
        print(f"Quantity   : {args.quantity}")
        print(f"Price      : {args.price}")
        print("===========================================")

        # Place order
        order = place_order(args.symbol, args.side, args.type, args.quantity, args.price)

        if order:
            print("\n========== Order Response ==========")
            print(f"Order ID     : {order.get('orderId')}")
            print(f"Status       : {order.get('status')}")
            print(f"Executed Qty : {order.get('executedQty')}")
            print(f"Avg Price    : {order.get('avgPrice')}")
            print("====================================")
            print("\nOrder placed successfully!")

        else:
            print("\nOrder failed. Check logs for details.")

    except Exception as e:
        logging.error(str(e))
        print(f"\nError: {e}")

if __name__ == "__main__":
    main()