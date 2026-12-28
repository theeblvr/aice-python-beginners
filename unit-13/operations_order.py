# Demonstrating order of operation
a = 1
b = 3
c = 5

# Without parentheses
result1 = a + b * c

# With parentheses
result2 = (a + b) * c

print(f"Without Parentheses: {result1}")
print(f"With Parentheses: {result2}")
print("\n------------------------------------")

# Score Tracker
score = 0

print(f"Starting score: {score}")

# Add points for  answering correctly
score += 10
print(f"Correct: {score}")

# Subract for wrong answer
score -= 5
print(f"Wrong: {score}")

# Bonus for trick question
score *= 2
print(f"Bonus: {score}")
print("\n------------------------------------")
# Final score
print(f"Final Score: {score}")

