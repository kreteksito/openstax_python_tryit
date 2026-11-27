"""Meal orders"""
print("**lunch**")
print("1: caesar salad\n2: spicy chicken wrap\n3: Butternut squash soup")
print()
print("**dinner**")
print("1: Backed salmon\n2: Trukey burger\n3: mushroom risotto") 
print()
menu_choice = input("lunch or dinner?: ")
meal_choice = int(input("1, 2 or 3?: "))
if menu_choice == "lunch":
    if meal_choice == 1:
        order = "Your order: Caesar salad"
    elif meal_choice == 2: 
        order = "Your order: spicy chicken wrap"
    else:
        order = "your order: butternut squash soup"

elif menu_choice == "dinner":
    if meal_choice == 1:
        order = "Your order: Baked salmon"
    elif meal_choice == 2: 
        order = "Your order: Turkey burger"
    else:
        order = "your order: Mushroom risotto"
print(order)