# Practical 2 – Data Types, Operators & Mutability
# Case Study 3: Inventory Challenge
# MCA Semester I – Python Programming

# Create an inventory dictionary
inventory = {"pen": 10, "notebook": 5}

# Create an alias: both names refer to the same dictionary
same_inventory = inventory

# Create a separate (shallow) copy of the dictionary
copied_inventory = inventory.copy()

# Update the pen quantity through the alias
same_inventory["pen"] += 2

# Update the notebook quantity in the copied dictionary
copied_inventory["notebook"] += 3

# Display the results
print("inventory:", inventory)
print("same_inventory:", same_inventory)
print("copied_inventory:", copied_inventory)
