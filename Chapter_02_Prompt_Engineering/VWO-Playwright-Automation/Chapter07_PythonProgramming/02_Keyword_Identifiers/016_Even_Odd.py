num = int(input("Enter a number ").strip())

if num>0:
    if num%2==0:
        print("Number is even")
    elif num ==0:
        print("Numner is Zero")
    else:
        print("Number is Odd")

else:
    print("Number is Negative")
