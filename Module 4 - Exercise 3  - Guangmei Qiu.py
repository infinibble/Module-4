

#Design a program that accepts three numbers from a user and 
#displays a message if the sum of any two numbers equals the third. 

#Ask user to enter two numbers
number_first = float(input("Please enter the first number: "))
number_second = float(input("Please enter the second number: "))
number_third = float(input("Please enter the third number: "))


#Use conditional statement to find if the sum of any two numbers equals the third.
if number_first == number_second + number_third:
    print(f"The first number {number_first} equals the sum of the sencond number {number_second}"
          f" and the third number {number_third}")
elif number_second == number_first + number_third:
    print(f"The second number {number_second} equals the sum of the first number {number_first}"
          f" and the third number {number_third}")
elif number_third == number_first + number_second:
    print(f"The third number {number_third} equals the sum of the first number {number_first}"
          f" and the second number {number_second}")
else:
    print("The sum of any two numbers you entered does not equals the third.")

