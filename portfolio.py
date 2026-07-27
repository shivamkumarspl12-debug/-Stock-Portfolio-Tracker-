# Dictionary of stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "MSFT": 330,
    "AMZN": 145
}

print("===== Stock Portfolio Tracker =====")

print("\nAvailable Stocks:")
for stock, price in stock_prices.items():
    print(f"{stock} : ${price}")

# Number of stocks
n = int(input("\nHow many different stocks do you own? "))

total = 0
portfolio = []

# User input
for i in range(n):

    stock = input("\nEnter stock name: ").upper()
    quantity = int(input("Enter quantity: "))

    if stock in stock_prices:
        investment = stock_prices[stock] * quantity
        total += investment

        portfolio.append((stock, quantity, investment))

        print(f"{stock} Investment = ${investment}")

    else:
        print("Stock not found!")

print("\n===== Portfolio Summary =====")

for stock, quantity, investment in portfolio:
    print(f"{stock} | Quantity: {quantity} | Value: ${investment}")

print("\nTotal Investment Value = $", total)

# Save to text file
file = open("portfolio.txt", "w")

file.write("Stock Portfolio Summary\n")
file.write("------------------------\n")

for stock, quantity, investment in portfolio:
    file.write(f"{stock} | Quantity: {quantity} | Value: ${investment}\n")

file.write(f"\nTotal Investment = ${total}")

file.close()

print("\nPortfolio saved successfully in portfolio.txt")
