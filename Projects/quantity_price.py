
def calculate_total_price(price, quantity):
    total_price = price * quantity
    return total_price


price = float(input("Please, what's the price of one product? "))
quantity = int(input("Please, how much quantity do you have? "))

total = calculate_total_price(price, quantity)

print("Total price:", total)
