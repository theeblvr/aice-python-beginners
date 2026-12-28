# Shopping Scenario
shoe = 2000
bag = 1000
quantity = 4
budget = 15000

total_bag_cost = quantity * bag
total_shoe_cost = quantity * shoe
amount = total_shoe_cost + total_bag_cost

print(f"Addition: {total_bag_cost + total_shoe_cost}")
print(f"Subtraction: {budget - amount}")
print(f"Multiplication: {bag * quantity}")
print(f"Division: {total_bag_cost / quantity}")
print(f"Floor Division: {budget // amount}")
print(f"Modulus: {total_bag_cost % bag}")
print(f"Exponentiation: {2**3}")
