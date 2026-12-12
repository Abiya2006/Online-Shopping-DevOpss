
def calculate_total(price, quantity):
    return price * quantity

def apply_discount(total, discount):
    return total - (total * discount / 100)

print("ONLINE SHOPPING APPLICATION")
print("Total Amount:", calculate_total(500, 2))
print("Discounted Amount:", apply_discount(1000, 10))
print("Thank you for shopping with us!")
