def calculate_discount(price, discount_percent):
    """
    Calculates the final price after applying a discount of 20% or more.
    """
    # Check if the discount is 20% or higher.
    if discount_percent >= 20:
        # If it is, calculate the discounted price.
        final_price = price - (price * discount_percent / 100)
    else:
        # If not, the final price is just the original price.
        final_price = price
    
    # Return the calculated final price.
    return final_price

# Get the original price from the user.
original_price = float(input("Enter the original price: "))

# Get the discount percentage from the user.
discount_percent = float(input("Enter the discount percentage: "))

# Call the function to get the final price.
final_price = calculate_discount(original_price, discount_percent)

# Print the result to the user.
print(f"The final price is: ${final_price:.2f}")

