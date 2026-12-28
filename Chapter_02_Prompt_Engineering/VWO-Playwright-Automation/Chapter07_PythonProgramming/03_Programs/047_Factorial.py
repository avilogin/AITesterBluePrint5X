"""
n = 5
Fact = 5×4×3×2×1 → 120
"""

num = int(input("Enter a number "))


if num < 0:
    print("Enter a positive number")

else:
    fac = 1
    for i in range(2, num + 1):
        fac = fac * i
    print("Factorial is ", fac)
