def stock_portfolio_tracker():
    print("Welcome to Stock Portfolio Tracker by CodeAlpha!")
    print("-" * 45)
    
    stock_prices = {
        "AAPL": 180,
        "TSLA": 250,
        "GOOGL": 140,
        "MSFT": 400,
        "AMZN": 175
    }
    
    print("Available Stocks & Prices per share:")
    for stock, price in stock_prices.items():
        print(f"  - {stock}: ${price}")
    print("-" * 45)
    
    portfolio = {}
    total_investment = 0
    
    while True:
        stock_name = input("Enter stock symbol (e.g., AAPL, TSLA) or type 'Done' to finish: ").upper()
        
        if stock_name == 'DONE':
            break
            
        if stock_name not in stock_prices:
            print("Stock not found in price list. Please choose from available stocks.")
            continue
            
        try:
            quantity = int(input(f"Enter quantity for {stock_name}: "))
            if quantity < 0:
                print("Quantity cannot be negative. Try again.")
                continue
        except ValueError:
            print("Please enter a valid numeric integer for quantity.")
            continue
            
        # Portfolio add 
        portfolio[stock_name] = quantity
        print(f"Added {quantity} shares of {stock_name}.\n")
        
    # 3. Total investment calculation 
    print("\n" + "=" * 30)
    print("--- Portfolio Summary ---")
    for stock, qty in portfolio.items():
        price_per_share = stock_prices[stock]
        stock_total = qty * price_per_share
        total_investment += stock_total
        print(f"{stock}: {qty} shares x ${price_per_share} = ${stock_total}")
        
    print("-" * 30)
    print(f"Total Portfolio Investment: ${total_investment}")
    print("=" * 30)
    
    # 4. Optional: Save result to a text file
    save_option = input("Do you want to save this report to a file? (yes/no): ").lower()
    if save_option == 'yes':
        with open("portfolio_report.txt", "w") as file:
            file.write("--- Stock Portfolio Report ---\n")
            for stock, qty in portfolio.items():
                file.write(f"{stock}: {qty} shares -> Cost: ${qty * stock_prices[stock]}\n")
            file.write(f"Total Investment: ${total_investment}\n")
        print("Report successfully saved as 'portfolio_report.txt'!")

if __name__ == "__main__":
    stock_portfolio_tracker()
