items = ["apple", "banana", "bread", "milk", "eggs"]
prices = [1.0, 0.5, 2.5, 1.8, 3.0]

cart = []  # to store chosen items

print("Welcome to the shop! Here are the items:\n")
for i in range(len(items)):
    print(f"{i+1}. {items[i]} - ${prices[i]}")

print("\nType the number of the item you want to buy.")
print("Type 0 to checkout.\n")

while True:
    choice = int(input("Enter item number (0 to checkout): "))
    if choice == 0:
        break
    elif 1 <= choice <= len(items):
        cart.append(choice - 1)  # store index of chosen item
        print(f"Added {items[choice-1]} to cart.")
    else:
        print("Invalid choice, try again.")

total = sum(prices[i] for i in cart)

discount_code = "SAVE10"
use_code = input("Enter discount code if you have one (or press Enter): ")

if use_code == discount_code:
    total *= 0.9 
    print("Discount applied! 10% off.")

print("\n--- Receipt ---")
for i in cart:
    print(f"{items[i]} - ${prices[i]}")
print(f"Total: ${total:.2f}")
print("Thank you for shopping!")
