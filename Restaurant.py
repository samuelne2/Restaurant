KING_CAKE = 4.95
CROISSANT = 3.95
CATFISH = 14.95
ROAST = 13.95
SAUSAGE = 12.95
GUMBO = 5.95
CRAWFISH_SLICE = 3.65
CRAWFISH_PIE = 22
TAX = 0.0945

quantity = 0
subtotal = 0

def printMenu():

    print("Boudreaux & Thibodeaux's Restaurant")
    print("------------------------------------")
    print("1. Croissant: $3.95")
    print("2. King Cake Slice: $4.95")
    print("3. Crawfish Pie (By the Slice): $3.65")
    print("4. Catfish Poboy: $14.95")
    print("5. Roast Beef Poboy: $13.95")
    print("6. Sausage Poboy: $12.95")
    print("7. Gumbo: $5.95")
    print("------------------------------------")

def calculatePie(slices):
    #See how many slices or whole pies in an order
    pies = slices / 8
    slices = slices % 8
    return(pies, slices)

printMenu()
order = str(input("What would you like to order? Type the appropiate number of the menu item: "))

if( (int(order) <= 0) or (int(order) >= 8) ):
    raise ValueError("Order needs to be within the options.")


while(order.upper() != "DONE"):

    if( (int(order) <= 0) or (int(order) >= 8) ):
        raise ValueError("Order needs to be within the options.")
    
    quantity = int(input("Quantity: "))

    if order == "1":
        items = quantity * CROISSANT
        print("Item added: ",quantity, "x Croissant - ${:.4}".format(items))
        print("\n")
        printMenu()
        subtotal += items

    elif order == "2":
        items = quantity * KING_CAKE
        print("Item added: ",quantity, "x King Cake Slice - ${:.4}".format(items))
        print("\n")
        printMenu()
        subtotal += items

    elif order == "3":
        crawfish_pies, crawfish_slices = calculatePie(quantity)
        items_pies = int(crawfish_pies) * CRAWFISH_PIE
        items_slices = crawfish_slices * CRAWFISH_SLICE
        items_t = items_slices + items_pies
        if(crawfish_slices >= 1):
            print("Item added: ",crawfish_slices, "x Crawfish Slice - $", items_slices)
        if(crawfish_pies >=  1):
            print("Item added: ",int(crawfish_pies), "x Crawfish Pie - $", items_pies)
        print("\n")
        printMenu()
        subtotal += items_t

    elif order == "4":
        items = quantity * CATFISH
        print("Item added: ",quantity, "x Catfish Poboy - ${:.4}".format(items))
        print("\n")
        printMenu()
        subtotal += items

    elif order == "5":
        items = quantity * ROAST
        print("Item added: ",quantity, "x Roast Beef Poboy - ${:.4}".format(items))
        print("\n")
        printMenu()
        subtotal += items

    elif order == "6":
        items = quantity * SAUSAGE
        print("Item added: ",quantity, "x Sausage Poboy - ${:.4}".format(items))
        print("\n")
        printMenu()
        subtotal += items

    elif order == "7":
        items = quantity * GUMBO
        print("Item added: ",quantity, "x Gumbo - ${:.4}".format(items))
        print("\n")
        printMenu()
        subtotal += items

    else:
        print("Sorry, that's not an appropiate response.")
        break

    order = input("What would you like to order? Type the appropiate number of the menu item or DONE when order is complete: ")

subtotal_T = subtotal * TAX
total = subtotal + subtotal_T
print("Your total is ${:.4}".format(total))