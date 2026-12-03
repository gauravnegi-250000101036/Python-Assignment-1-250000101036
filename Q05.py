# Assignment No. 1
# Question No. 5
# Python Programming Assignment

# Demonstrate valid and invalid Python identifiers

valid_names = ["student_name", "_total", "marks1", "rollNumber"]
invalid_names = ["1student", "student-name", "class", "total marks"]

print("Valid identifiers:")
for name in valid_names:
    print(name)

print("\nInvalid identifiers:")
for name in invalid_names:
    print(name)

# Check an invalid identifier safely; it is shown as text, not used as a variable.
try:
    exec("1student = 10")
except SyntaxError:
    print("\n'1student' is invalid because an identifier cannot start with a digit.")
