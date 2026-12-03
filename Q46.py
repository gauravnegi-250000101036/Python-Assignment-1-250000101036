# Assignment No. 1
# Question No. 46
# Python Programming Assignment

# Accept five subject marks and display their total
total = 0

for i in range(1, 6):
    mark = float(input(f"Enter marks for subject {i}: "))
    total += mark

print("Total marks =", total)
