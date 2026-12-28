#write a program to check if the provided year is leap year or not.
 
year = int(input("Enter a year "))

if (year % 400 ==0) or (year % 4 ==0 and year % 100 !=0):
    print(year," is a leap year")
else:
    print(year," is not a leap year")