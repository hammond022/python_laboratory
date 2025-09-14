product = ["first", "second", "third"]
quantity = [0, 0 ,0 ]
price = [0, 0, 0]
for index, item in enumerate(product):
    product[index] = input(f"input {product[index]} product: ")
    quantity[index] = int(input("input quantity: "))
    price[index] = int(input("Input price: "))

print("Cart Summary: ")
for index, item in enumerate(product):
    print(f"{quantity[index]} x {product[index]} @ ₱{price[index]:.2f} = ₱{price[index] * quantity[index]:.2f}")
print("-------------------------------")
total = 0 
for index, item in enumerate(price):
    total += price[index] * quantity[index]
print(f"Total: ₱{total:.2f}")
