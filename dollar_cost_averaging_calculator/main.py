



def main():
    first_stock_shares = float(input("How many shares were initially bought?: "))
    first_stock_price = float(input("What price did you buy it for?: "))
    first_total_cost = first_stock_shares * first_stock_price
    
    second_stock_shares = float(input("How many MORE shares were bought?: "))
    second_stock_price = float(input("What price was it bought at?: "))
    second_total_cost = second_stock_shares * second_stock_price
    
    combined_shares = first_stock_shares + second_stock_shares
    combined_total_cost = first_total_cost + second_total_cost

    new_price = combined_total_cost / combined_shares

    print(f"The new dollar_cost_average price is: ${new_price:.2f}")



    
    

if __name__ == "__main__":
    main()