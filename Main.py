from pyscript import document

try:
    price = float(input("Enter the price of one item: "))
    quantity = int(input("Enter the quantity: "))
except ValueError:
    print("Please enter numbers only.")
else:
    if quantity <= 0:
        print("Quantity must be at least 1")
    else:
        total = price * quantity
        if total >= 200:
            total = total * 0.90
        elif total >= 100:
            total = total * 0.95
        else:
            total = total
        print(round(total, 2))