# Topic 3: Python Fundamentals for Data Analysis

# This script covers basic Python concepts useful for data analysis.

# Variables and Data Types
name = "Data Analyst"  # String
age = 25  # Integer
height = 5.9  # Float
is_student = True  # Boolean

print(f"Name: {name}, Age: {age}, Height: {height}, Student: {is_student}")

# Lists (useful for storing data collections)
numbers = [1, 2, 3, 4, 5]
names = ["Alice", "Bob", "Charlie"]
mixed = [1, "hello", 3.14, True]

print(f"Numbers: {numbers}")
print(f"Names: {names}")
print(f"Mixed list: {mixed}")

# Accessing list elements
print(f"First number: {numbers[0]}")
print(f"Last name: {names[-1]}")

# Dictionaries (key-value pairs, like data records)
person = {
    "name": "Alice",
    "age": 30,
    "city": "New York"
}

print(f"Person: {person}")
print(f"Alice's age: {person['age']}")

# Loops
print("Counting with a for loop:")
for i in range(1, 6):
    print(i)

print("Iterating over a list:")
for name in names:
    print(f"Hello, {name}!")

# Conditional statements
score = 85
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
else:
    grade = "C"

print(f"Score: {score}, Grade: {grade}")

# Functions
def calculate_average(data):
    """Calculate the average of a list of numbers."""
    if not data:
        return 0
    return sum(data) / len(data)

test_data = [10, 20, 30, 40, 50]
avg = calculate_average(test_data)
print(f"Average of {test_data}: {avg}")

# List comprehensions (concise way to create lists)
squares = [x**2 for x in range(1, 6)]
print(f"Squares: {squares}")

# Working with strings
text = "Python for Data Analysis"
print(f"Uppercase: {text.upper()}")
print(f"Length: {len(text)}")
print(f"Contains 'Data': {'Data' in text}")

print("Fundamentals covered! Ready for data libraries.")