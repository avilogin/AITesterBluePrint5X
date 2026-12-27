num1 = int(input("Enter the Number "))
num2 = int(input("Enter the Number "))
num3 = int(input("Enter the Number "))

if num1>num2 and num1>num3:
    print(num1, " is the Greatest")

elif num2>num1 and num2>num3:
    print(num2, " is the Greatest")

else:
    print(num3," is the Greatest")