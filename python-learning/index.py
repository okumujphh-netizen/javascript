# Customer information
customer_name = "John"
product_price = 5000
quantity = 3

# Arithmetic operators
total = product_price * quantity

# Discount calculation
if total >= 15000:
    discount = total * 0.10

elif total >= 10000:
    discount = total * 0.05

else:
    discount = 0

# Calculate final price
final_price = total - discount

# Display results
print("CUSTOMER ORDER")
print("-------------------")
print("Customer:", customer_name)
print("Total:", total)
print("Discount:", discount)
print("Final Price:", final_price)