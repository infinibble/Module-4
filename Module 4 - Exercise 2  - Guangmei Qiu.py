
#Design a program that accepts two numbers from a user and displays one of the following messages: 
#First is larger, Second is larger, Numbers are equal.

#Ask user to enter two numbers
number_first = float(input("Please enter the first number: "))
number_second = float(input("Please enter the second number: "))

#Use conditional statement to compare two numbers
if number_first > number_second:
    print("The first number is larger")
elif number_first < number_second:
    print("The second number is larger")
else:
    print("The two numbers are equal")
