
# Stock Portfolio Tracker

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190
}

portfolio = []
total_investment = 0

print("\n===== STOCK PORTFOLIO TRACKER =====")

print("\nAvailable Stocks:")
for stock, price in stock_prices.items():
    print(f"{stock} : ${price}")

while True:
    stock_name = input("\nEnter stock name (or DONE to finish): ").upper().strip()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("Stock not available. Please try again.")
        continue

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            continue

    except ValueError:
        print("Please enter a valid number.")
        continue

    price = stock_prices[stock_name]
    investment = price * quantity

    portfolio.append({
        "stock": stock_name,
        "quantity": quantity,
        "price": price,
        "investment": investment
    })

    total_investment += investment

    print(f"{stock_name} added successfully!")
    print(f"Investment: ${investment}")


print("\n===== PORTFOLIO SUMMARY =====")

for item in portfolio:
    print(
        f"{item['stock']} | Quantity: {item['quantity']} | "
        f"Price: ${item['price']} | Total: ${item['investment']}"
    )

print("\nTotal Investment: $", total_investment)

# Save portfolio to a text file
with open("portfolio_report.txt", "w") as file:
    file.write("STOCK PORTFOLIO REPORT\n")
    file.write("======================\n")

    for item in portfolio:
        file.write(
            f"{item['stock']} | Quantity: {item['quantity']} | "
            f"Price: ${item['price']} | Total: ${item['investment']}\n"
        )

    file.write(f"\nTotal Investment: ${total_investment}")

print("\nPortfolio report saved successfully!")

