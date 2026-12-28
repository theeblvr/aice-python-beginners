notebooks = 45
students = 6

complete_shares = notebooks // students

leftovers = notebooks % students

# Display results
print(f"Total Notebooks: {notebooks}")
print(f"Number of Students: {students}")
print(f"Each students gets: {complete_shares} notebooks")
print(f"Leftover notebooks: {leftovers}")

# Check if number is even or odd
if notebooks %2 == 0:
    print(f"{notebooks} is an Even number.")
else:
    print(f"{notebooks} is an Odd number.")
