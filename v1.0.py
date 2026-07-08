# ----------------------------
# Smart Supermarket v1.0
# Author: Mariia Lukashenko
# Date: 08.07.2026
# ----------------------------

products = ["bread", "milk", "cheese"]

price_list = {
    "bread": 15,
    "milk": 20,
    "cheese": 35}

total_count = 0
total_amount = 0
cart = []


name = input("What is your name? ")

while True:
    choose = input("Choose the product(s):\n Bread \n Milk \n Cheese \n  stop - EXIT\n").lower()
    if choose == "stop":
        break
    elif choose in products:
        print("Add to the cart")
        total_count +=1
        price = price_list[choose]
        total_amount += price
        cart.append(choose)
    else:
        print("Doesn`t exist") 

for product in cart:
    quantity = cart.count(product)


print("================================\n"
      "       SMART SUPERMARKET\n"
      "================================\n")
print("Hello, " + name.title() + "!\n")
print("Products:\n")


printed = [] 
for product in cart:
    if product in printed:
        ...
    else:
        printed.append(product)
        product_count = 0
        for item in cart:
            if item == product:
                product_count += 1
        print(product.ljust(10).title(), "x",product_count)


print("\n-------------------------------\n")
print("Items :", total_count)
print("Total :", total_amount, " zł\n")
print("Thank you for shopping!")
