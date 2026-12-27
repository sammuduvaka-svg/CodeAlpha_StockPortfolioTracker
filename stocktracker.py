stocks = {"AAPL": 180, "TSLA": 250, "GOOG": 150}  # name: price
total = 0                                   # starts at zero

while True:                                 # keep asking
    name = input("Stock name (or DONE): ").upper()
    if name == "DONE":
        break                               # stop the loop
    if name in stocks:
        quantity = int(input("Quantity: "))
        value = stocks[name] * quantity     # price × quantity
        total = total + value               # add to total
        print(name, "value:", value)
    else:
        print("Stock not found")

print("Total Investment Value:", total)