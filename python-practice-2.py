customer = input("Enter customer name: ")

total = 0
num = 0
item = input("Enter item name (or 'done' to finish): ")
while(item != "done"):
    num += 1
    price = float(input("Enter price: "))
    total += price
    item = input("Enter item name (or 'done' to finish): ")

time = int(input("Enter current hour (0-23): "))

if(time >= 6 and time < 12):
    time_period = "Morning discount"
    disc = total * 0.1
elif(time >=12 and time < 17):
    time_period = "No discount"
    disc = 0
elif(time >= 17 and time < 22):
    time_period = "Evening discount"
    disc = total * 0.05
else:
    time_period = "Closed"
    disc = 0    

tip = (total - disc) * 0.1

if(customer[0].upper() == 'A' or customer[0].upper() == 'S'):
    status = "VIP customer"
else:
    status = "Regular customer"

print()
print("Customer : ", customer.upper() )
print("Items : ", num)
print("Subtotal : ", total, "KZT")
print("-"*30)
print("Time period : ", time_period)
print("Discount : ", disc)
print("Tip (10%) : ", tip)
print("Total : ", total - disc + tip)
print("-"*30)
print("Name uppercase : ", customer.upper())
print("Name lowercase : ", customer.lower())
print("Name length : ", len(customer))
print(status)
