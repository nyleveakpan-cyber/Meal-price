# Meal Price Calculator
# Creativity: This program adds a discount feature. If the subtotal is above $50,
# the customer gets a 5% discount before sales tax is calculated.

# Ask the user for the price of meals
child_meal_price = float(input("What is the price of a child's meal? "))
adult_meal_price = float(input("What is the price of an adult's meal? "))

# Ask the user for the number of children and adults
num_children = int(input("How many children are there? "))
num_adults = int(input("How many adults are there? "))

# Compute the subtotal
subtotal = (child_meal_price * num_children) + (adult_meal_price * num_adults)

# Apply creativity feature: discount if subtotal is above $50
discount = 0
if subtotal > 50:
    discount = subtotal * 0.05
    subtotal = subtotal - discount

# Display the subtotal
print(f"Subtotal: ${subtotal:.2f}")

# Ask the user for the sales tax rate
sales_tax_rate = float(input("What is the sales tax rate? "))

# Compute the sales tax
sales_tax = subtotal * (sales_tax_rate / 100)
print(f"Sales Tax: ${sales_tax:.2f}")

# Compute the total
total = subtotal + sales_tax
print(f"Total: ${total:.2f}")

# Ask the user for the payment amount
payment_amount = float(input("What is the payment amount? "))

# Compute the change
change = payment_amount - total
print(f"Change: ${change:.2f}")