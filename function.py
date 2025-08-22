def calculate_discount(price, discount_percent):
    """
    Calculate the final price after applying a discount.
    
    Parameters:
    price (float): The original price of the item.
    discount_percent (float): The discount percentage.
    
    Returns:
    float: The final price after the discount is applied if the discount
           is 20% or higher; otherwise, the original price.
    """
    if discount_percent >= 20:
        return price - (price * discount_percent / 100)
    else:
        return price


try:
    price = float(input("Enter the original price of the item: "))
    discount_percent = float(input("Enter the discount percentage: "))

    final_price = calculate_discount(price, discount_percent)
    print(f"The final price is: {final_price:.2f}")

except ValueError:
    print("Please enter valid numeric values.")
