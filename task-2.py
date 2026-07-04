stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 130
}

portfolio = {}
total = 0

print("Stock Portfolio Tracker")

while True:
    stock = input("Enter stock name (or done): ").upper()

    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("Stock not available")
        continue

    qty = int(input("Enter quantity: "))
    portfolio[stock] = qty

print("\nYour Portfolio:")

for stock in portfolio:
    price = stock_prices[stock]
    value = price * portfolio[stock]
    total += value
    print(stock, ":", portfolio[stock], "x", price, "=", value)

print("Total Investment:", total)

choice = input("Save to file? (yes/no): ")

if choice == "yes":
    with open("portfolio.txt", "w") as f:
        for stock in portfolio:
            price = stock_prices[stock]
            value = price * portfolio[stock]
            f.write(f"{stock} {portfolio[stock]} {value}\n")

        f.write(f"Total {total}")

    print("Saved")
