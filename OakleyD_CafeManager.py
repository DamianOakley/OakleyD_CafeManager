#Damian Oakley

#This program mainly holds the same functions that were stated to be required, and the same tasks and deliverables are run.
#There are also extra functions to calculate the average line total (average_line_total()) and most expensive item (most_expensive_item()).
#The only unique addition is rounding each result in the reciept to two decimal places, as well as the average line total and most expensive item in view_cart().
#Additionally, I ensured that pressing enter on view_cart() and remove_item() would ensure the menu would be brought back up.

item = []
price = []
quantity = []
cafe_name = "Muncho's Munchy Cafe"
tax_rate = 0.095
discount_used = False

     #The title that appears when the program is run.
def show_banner():
    print("-------------------------------------------")
    print(cafe_name, "- Tax Rate:", tax_rate)
    print("-------------------------------------------")


    #The main menu where the user navigates the program.
def main_menu():
    print("-------------------------------------------")
    print("{1} Add Items")
    print("{2} View Cart")
    print("{3} Remove Items")
    print("{4} Checkout")
    print("{5} Quit")
    menu_choice = int(input("Select an option!"))
    print("-------------------------------------------")
    try:
        if menu_choice > 5 or menu_choice < 1:
            raise ValueError("Sorry, please try again.")
        return menu_choice
    except ValueError:
            print("Sorry, please try again.")   
            return main_menu()


    #The option to add items, their prices, and their quantities.
def add_items():
    while True:
        item_input = input("Name of item:")
        if item_input.upper() == "BACK":
            break
        if item_input == "":
            print("Sorry, you must enter an item.")
            continue
        while True:
            price_input = input("Price of item:")
            try:
                price_v = float(price_input)
                if price_v <= 0:
                    raise ValueError("Sorry, the price cannot be a negative value.")
                break
            except ValueError:
                    print("Sorry, the price cannot be zero or a negative value.")
        while True:
            quantity_input = input("Quantity of item:")
            try:
                quantity_v = int(quantity_input)
                if quantity_v <= 0:
                    raise ValueError("Sorry, the quantity cannot be a negative value.")
                break
            except ValueError:
                    print("Sorry, the quantity cannot be zero or a negative value.")
        item.append(item_input.title())
        price.append(price_v)
        quantity.append(quantity_v)
    
    #The option to view the cart containing your item selections.
def view_cart():
    if not len(item) == len(price) == len(quantity):
        print("Sorry, you must have one value per item.")
    for item1, item2, item3 in zip(item, price, quantity):
        print(f"{item1}  ${item2}  x{item3:.2f}  =  ${item2*item3}")
    ave_line = average_line_total()
    print(f"Subtotal of cart: ${compute_subtotal():.2f}")
    print(f"Average line total of cart: ${ave_line:.2f}")
    item_name, item_price = most_expensive_item()
    if item_name:
        print(f"Most expensive item in cart: {item_name} at ${item_price:.2f} per unit.")
    leave_cart = input("Enter anything to go back to the menu.")

    #Determines the cart's average line total.
def average_line_total():
    if len(item) == 0:
        return 0
    cart_total = sum(p*q for p, q in zip(price, quantity))
    return cart_total/len(item)

    #Determines the most expensive item in the cart.
def most_expensive_item():
    if not item:
        return None, 0
    highest_price = max(price)
    for i, p in zip(item, price):
        if p == highest_price:
            return i, p

    #Determines the subtotal of the cart.
def compute_subtotal()->float:
    subtotal = 0
    for p, q in zip(price, quantity):
        subtotal += p*q
    return subtotal

    #The option to remove items from the cart.
def remove_item():
    n = 1
    for item1, item2, item3 in zip(item, price, quantity):
        print(f"{n}. {item1}  ${item2}  x{item3}")
        n += 1
    remove_choice = (input("Type the number of the item you wish to delete."))
    if remove_choice == "":
        return 
    try: 
        index = int(remove_choice) - 1
        if 0 <= index < len(item):
            item.pop(index)
            price.pop(index)
            quantity.pop(index)
        else:
            print("Sorry, please enter a valid number.")
    except ValueError:
        print("Sorry, please enter a valid number.")

    #The option to checkout using the current cart.
def checkout():
    subtotal = compute_subtotal()
    print("CHECKOUT")
    print(f"Cart subtotal: ${subtotal}")
    discounted_subtotal = apply_discount(subtotal)
    tax = compute_tax(discounted_subtotal)
    discount_amount = subtotal - discounted_subtotal
    total = discounted_subtotal + tax
    print("-------------------------------------------")
    print("---RECIEPT---")
    print(f"Subtotal: ${subtotal:.2f}")
    print(f"Discount: -${discount_amount:.2f}")
    print(f"Tax: ${tax:.2f}")
    print(f"TOTAL: ${total:.2f}")
    print("Thank you for shopping at Muncho's Munchy Cafe!")
    
    #Sets up the discount code to be entered.
def apply_discount(subtotal):
    discount = (input("Enter discount code: (Or type anything to skip.)"))
    global discount_used
    if discount_used:
        print("Code already used!")
        return subtotal
    if discount == "STUDENT10":
        discounted_subtotal = subtotal*0.90
        discount_used = True
        return discounted_subtotal
    else:
        return subtotal

    #Determines the tax of the sale.
def compute_tax(discounted_subtotal):
    return discounted_subtotal*tax_rate
    
    #The main program.
def cafe():     
    show_banner()
    menu_choice = 0
    while menu_choice != 5:
        menu_choice = main_menu()
        if menu_choice == 1:
            add_items()
        elif menu_choice == 2:
            view_cart()
        elif menu_choice == 3:
            remove_item()
        elif menu_choice == 4:
            checkout()
        elif menu_choice == 5:
            print("Thank you for using the program. Have a nice day!")
cafe()
     



