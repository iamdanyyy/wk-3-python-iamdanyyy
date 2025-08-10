def calculate_discount(price, discount_percent): # Function to calculate the final price after applying the discount
    if discount_percent >= 20:
        new_price = price * (1 - (discount_percent / 100))
    else:
        new_price = price
    return new_price

price = int(input("Enter the price of the item: "))
discount_percent = int(input("Enter the discount percentage: "))
final_price = calculate_discount(price, discount_percent)
print("The final price after discount is: " + str(final_price)) # Display the final price