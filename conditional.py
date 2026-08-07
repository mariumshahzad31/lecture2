#conditional logic
num = int(input("Enter a number: "))
if num % 2 == 0:
    print("Even")
else:
    print("Odd")

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a >= b and a >= c:
    print("Greatest:", a)
elif b >= a and b >= c:
    print("Greatest:", b)
else:
    print("Greatest:", c)

num = int(input("Enter a number: "))
if num % 7 == 0:
    print(num, "is a multiple of 7")
else:
    print(num, "is not a multiple of 7")

year = int(input("Enter year: "))
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print("Leap year")
else:
    print("Not a leap year")

p1 = float(input("Airline 1 price: "))
p2 = float(input("Airline 2 price: "))
p3 = float(input("Airline 3 price: "))
print("Cheapest fare:", min(p1, p2, p3))

customer_num = int(input("Enter customer number: "))
if customer_num % 5 == 0:
    print("Eligible for discount")
else:
    print("Not eligible")