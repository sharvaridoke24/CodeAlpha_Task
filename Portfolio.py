# Stock Portfolio Tracker
# Predefined stock prices 
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 130,
    "MSFT": 320
}

portfolio = {}  # to store user’s stocks and quantity
total_investment = 0

print("Available Stocks:", stock_prices)

while True:
    stock = input("Enter stock symbol (or 'done' to finish): ").upper()
    if stock == "DONE":
        break
    if stock in stock_prices:
        qty = int(input(f"Enter quantity of {stock}: "))
        portfolio[stock] = portfolio.get(stock, 0) + qty
    else:
        print("Stock not found! Please choose from available stocks.")

# Calculate total investment
print("\nYour Portfolio:")
for stock, qty in portfolio.items():
    value = qty * stock_prices[stock]
    print(f"{stock} - {qty} shares → ${value}")
    total_investment += value

print("\nTotal Investment Value: $", total_investment)

