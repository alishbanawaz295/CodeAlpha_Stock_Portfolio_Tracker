# ====================================================================
# PROJECT: STOCK PORTFOLIO TRACKER
# COMPANY: CodeAlpha Internship Task
# ====================================================================

# 1. Hardcoded dictionary for stock prices (As required by instructions)
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "MSFT": 400,
    "NVDA": 120,
    "GOOG": 150
}

def main():
    print("=============================================")
    print("      WELCOME TO STOCK PORTFOLIO TRACKER      ")
    print("=============================================\n")
    
    portfolio = {}
    total_portfolio_value = 0
    
    # 2. Main loop to get user input
    while True:
        print("Available Stocks to track:", ", ".join(stock_prices.keys()))
        stock_name = input("Enter stock symbol (or type 'EXIT' to finish): ").upper().strip()
        
        if stock_name == 'EXIT':
            break
            
        if stock_name in stock_prices:
            try:
                quantity = input(f"Enter number of shares for {stock_name}: ")
                # Validation to ensure it's a positive integer
                quantity = int(quantity)
                if quantity <= 0:
                    print("❌ Quantity must be greater than 0.\n")
                    continue
                    
                price = stock_prices[stock_name]
                investment = quantity * price
                
                # Store in dictionary
                if stock_name in portfolio:
                    portfolio[stock_name]['quantity'] += quantity
                    portfolio[stock_name]['total_value'] += investment
                else:
                    portfolio[stock_name] = {"quantity": quantity, "total_value": investment}
                    
                total_portfolio_value += investment
                print(f"✅ Added: {quantity} shares of {stock_name} (Value: ${investment})\n")
                
            except ValueError:
                print("❌ Invalid input! Please enter a valid whole number for quantity.\n")
        else:
            print(f"❌ '{stock_name}' is not in our system. Please choose from the available list.\n")

    # 3. Display Final Results
    if portfolio:
        print("\n=============================================")
        print("             YOUR FINAL PORTFOLIO            ")
        print("=============================================")
        for stock, info in portfolio.items():
            print(f"📈 {stock}: {info['quantity']} Shares | Total Value: ${info['total_value']}")
        print("---------------------------------------------")
        print(f"💰 TOTAL INVESTMENT VALUE: ${total_portfolio_value}")
        print("=============================================\n")
        
        # 4. File Handling: Save results to a .txt file
        try:
            with open("portfolio_report.txt", "w") as file:
                file.write("=============================================\n")
                file.write("         STOCK PORTFOLIO REPORT              \n")
                file.write("=============================================\n")
                for stock, info in portfolio.items():
                    file.write(f"{stock}: {info['quantity']} Shares | Value: ${info['total_value']}\n")
                file.write("---------------------------------------------\n")
                file.write(f"TOTAL INVESTMENT VALUE: ${total_portfolio_value}\n")
                file.write("=============================================\n")
            print("📝 Report successfully saved to 'portfolio_report.txt'!")
        except Exception as e:
            print(f"⚠️ Could not save file due to: {e}")
    else:
        print("\n👋 No stocks were added to the portfolio. Goodbye!")

if __name__ == "__main__":
    main()