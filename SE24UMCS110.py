import math

product_catalog = {
"E01":("Laptop", 70000.0, 8),
"E02": ("Smartphone", 30000.0, 12), 
"E03": ("Smartwatch", 8000.0, 20),
"E04": ("Headphones", 2500.0, 25)
}

orders = []


def display_catalog(product_catalog):
    print("\nID | Name | Price | stock")
    for key,value in product_catalog.items():
        print(key,"|" , value[0], "|" , value[1], "|",  value[2])


def place_order(product_catalog):
    try:
        ID = input("enter product ID: ")
        if ID not in product_catalog:
            print("wrong product ID")
            return
        try:
            quantity = int(input("enter quantity: "))
        except ValueError:
            print("please enter a valid number!")
            return
        if quantity <= 0:
            print("quantity must be positive")
            return
        if quantity > product_catalog[ID][2]:
            print("cannot select more than available stock")
            return
        price = product_catalog[ID][1]
        order_total = price * quantity
        if order_total > 10000:
            order_total = order_total * 0.9
        final_amount = math.ceil(order_total)
        name = product_catalog[ID][0]
        price = product_catalog[ID][1]
        new_stock = product_catalog[ID][2] - quantity
        product_catalog[ID] = (name , price , new_stock)
        print("final bill is:  ", final_amount)
        try:
            rating = int(input("enter rating (1-5): "))
        except ValueError:
            print("please enter a valid number!")
            return
        if rating < 1 or rating > 5:
            print("invalid rating, must be between 1 and 5")
            return
        orders.append({"product_id": ID , "quantity": quantity , "bill_amount": final_amount , "rating": rating})
        print("order placed successfully!")
    except Exception as e:
        print("unexpected error: ", e)


def view_analytics():
    if not orders:
        print("no orders yet")
        return
    total_amount = 0
    for revenue in orders:
        total_amount += revenue["bill_amount"]
    print("total revenue = ",total_amount)
    frequency = {}
    for order in orders: 
        ID = order['product_id']
        if ID in frequency:
            frequency[ID] += 1
        else:
            frequency[ID] = 1
    most_frequent = max(frequency , key = frequency.get)
    print("most frequently bought items are: ", most_frequent)
    ratings = {}
    for order in orders:
        ID = order["product_id"]
        if ID not in ratings:
            ratings[ID] = []
        ratings[ID].append(order["rating"]) 
    avg_ratings = {}
    for ID in ratings:
        avg_ratings[ID] = sum(ratings[ID]) / len(ratings[ID])
    highest_rated = max(avg_ratings, key=avg_ratings.get)
    print("highest rated product: ", highest_rated)
    print("average ratings: ", avg_ratings)
    print("\nremaining stock: ")
    for key,value in product_catalog.items():
        print(key , "|" , value[0]," | stock remaining: ", value[2])


def save_report():
    if not orders:
        print("no orders to save!")
        return
    with open("/Users/rohansiddharth/Desktop/orders_report.txt", "a") as f:
        for order in orders:
            f.write(order["product_id"] + ", " + str(order["quantity"]) + ", " + str(order["bill_amount"]) + ", " + str(order["rating"]) + "\n")
    print("report saved successfully!")


while True:
    print("\n-----Menu-------")
    print("1. display product catalog ")
    print("2. Place Order")
    print("3. view analytics summary")
    print("4. save order report to file")
    print("5. exit")
    choice = input("\nenter your choice: ")
    if choice == "5":
        break
    elif choice == "1":
        display_catalog(product_catalog)
    elif choice == "2":
        place_order(product_catalog)
    elif choice == "3":
        view_analytics()
    elif choice == "4":
        save_report()
    else:
        print("invalid choice, try again")



