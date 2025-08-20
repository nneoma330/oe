def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price
    else:
        return price
    
original_price = float(input("100: "))
discount = float(input("25: "))

# Call the function
final_price = calculate_discount(original_price, discount)

# Print result
if discount >= 20:
    print(f"Final Price after {discount}% discount: {final_price}")
else:
    print(f"No discount applied. Original Price: {final_price}")

