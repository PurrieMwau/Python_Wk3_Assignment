def  calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price
    else:
        return price

try:
    original_price = float(input("Enter the original price of the item:"))
    discount = float(input("Enter the discount percentage:"))

    final_price = calculate_discount(original_price, discount)

    if final_price < original_price:
        print(f"Discount available! Final price: Ksh{final_price}")
    else:
        print(f"No discount available. Final price: Ksh{original_price}")
except ValueError:
    print("Please enter valid numeric values for price and discount.")

