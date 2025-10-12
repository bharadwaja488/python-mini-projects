from datetime import datetime

name = input("Enter your name: ")

lists = '''
Rice    Rs 50/kg
sugar   Rs 40/kg
salt    Rs 20/kg
oil     Rs 80/litre
panner  Rs 110/kg
Maggi   Rs 50/kg
Boost   Rs 90/each 
colgate Rs 85/each
'''

# declaration
price = 0
pricelist = []
totalprice = 0
ilist = []
qlist = []
plist = []

# rates for items 
items = {'rice': 50, 'sugar': 40, 'salt': 20, 'oil': 80, 'panner': 110, 'maggi': 50, 'boost': 90, 'colgate': 85}

option = int(input("For list of items press 1: "))
if option == 1:
    print(lists)

for i in range(len(items)):
    inp1 = int(input("If you want to buy press 1 or press 2 to exit: "))
    if inp1 == 2:
        break
    elif inp1 == 1:
        item = input("Enter your item: ").lower()
        quantity = int(input("Enter quantity: "))

        if item in items.keys():
            price = quantity * (items[item])
            pricelist.append((item, quantity, items[item], price))
            totalprice += price
            ilist.append(item)
            qlist.append(quantity)
            plist.append(price)
        else:
            print("Sorry, you entered item is not available.")
    else:
        print("You entered wrong number.")

inp = input("Can I bill the items (yes or no): ").lower()

if inp == 'yes' and totalprice != 0:
    gst = (totalprice * 5) / 100
    finalamount = gst + totalprice

    print(25 * "=", "bharadwaja supermarket", 25 * "=")
    print(28 * " ", "wanaparthy")
    print("Name:", name, 30 * " ", "Date:", datetime.now())
    print(75 * "-")
    print("sno", 8 * " ", 'items', 8 * " ", 'Quantity', 3 * " ", 'price')

    for i in range(len(pricelist)):
        print(i + 1, 8 * ' ', ilist[i], 10 * ' ', qlist[i], 10 * ' ', plist[i])

    print(75 * "-")
    print(50 * " ", 'TotalAmount:', 'Rs', totalprice)
    print("gst amount", 50 * " ", 'Rs', gst)
    print(75 * "-")
    print(50 * " ", 'finalAmount:', 'Rs', finalamount)
    print(75 * "-")
    print(50 * " ", "Thanks for visiting")
    print(75 * "-")

elif inp == 'yes' and totalprice == 0:
    print("No items were purchased.")
else:
    print("Billing cancelled.")

           
