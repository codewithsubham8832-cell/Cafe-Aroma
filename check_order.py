from database import show_orders

orders = show_orders()

for order in orders:
    print(order)