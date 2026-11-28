import csv
from datetime import datetime

OUTPUT_FILE = "portfolio_summary.csv"


def get_positive_number(prompt):
    """Ask until the user enters a number greater than zero."""
    while True:
        try:
            value = float(input(prompt))
            if value > 0:
                return value
            print("Enter a number greater than zero.")
        except ValueError:
            print("Enter a valid number, such as 25 or 25.50.")


def main():
    portfolio = {}

    print("Portfolio Tracker")
    print("Enter each holding's buy price, share quantity, and current price.")
    print("")

    while True:
        ticker = input("Ticker symbol (or press Enter to finish): ").strip().upper()

        if not ticker:
            break

        if not ticker.isalpha():
            print("Enter a ticker using letters only.")
            continue

        if ticker in portfolio:
            print(f"{ticker} is already in the portfolio. Enter it only once.")
            continue

        buy_price = get_positive_number(f"Buy price for {ticker}: $")
        quantity = get_positive_number(f"Number of {ticker} shares: ")
        current_price = get_positive_number(f"Current price for {ticker}: $")

        invested = buy_price * quantity
        market_value = current_price * quantity
        gain_loss = market_value - invested
        percent_change = (gain_loss / invested) * 100

        portfolio[ticker] = {
            "buy_price": buy_price,
            "quantity": quantity,
            "current_price": current_price,
            "invested": invested,
            "market_value": market_value,
            "gain_loss": gain_loss,
            "percent_change": percent_change,
        }

        print(f"Added {ticker}.\n")

    if not portfolio:
        print("No holdings were entered. No CSV file was created.")
        return

    total_invested = sum(item["invested"] for item in portfolio.values())
    total_market_value = sum(item["market_value"] for item in portfolio.values())
    total_gain_loss = total_market_value - total_invested
    total_percent_change = (total_gain_loss / total_invested) * 100

    print("\nPortfolio Summary")
    print("-" * 90)
    print(
        f"{'Ticker':<10}{'Shares':>10}{'Buy Price':>14}"
        f"{'Current':>14}{'Invested':>14}{'Value':>14}{'Gain/Loss %':>14}"
    )
    print("-" * 90)

    for ticker, item in portfolio.items():
        print(
            f"{ticker:<10}{item['quantity']:>10.2f}"
            f"${item['buy_price']:>13.2f}${item['current_price']:>13.2f}"
            f"${item['invested']:>13.2f}${item['market_value']:>13.2f}"
            f"{item['percent_change']:>13.2f}%"
        )

    print("-" * 90)
    print(f"Total invested:     ${total_invested:,.2f}")
    print(f"Current value:      ${total_market_value:,.2f}")
    print(f"Total gain/loss:    ${total_gain_loss:,.2f} ({total_percent_change:.2f}%)")

    # Save the transaction and portfolio summary to a CSV file.
    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as csv_file:
        writer = csv.writer(csv_file)

        writer.writerow([
            "Ticker",
            "Shares",
            "Buy Price",
            "Current Price",
            "Invested",
            "Market Value",
            "Gain/Loss",
            "Gain/Loss Percent",
            "Summary Created",
        ])

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        for ticker, item in portfolio.items():
            writer.writerow([
                ticker,
                item["quantity"],
                item["buy_price"],
                item["current_price"],
                item["invested"],
                item["market_value"],
                item["gain_loss"],
                item["percent_change"],
                timestamp,
            ])

        writer.writerow([
            "TOTAL",
            "",
            "",
            "",
            total_invested,
            total_market_value,
            total_gain_loss,
            total_percent_change,
            timestamp,
        ])

    print(f"\nSummary saved to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()