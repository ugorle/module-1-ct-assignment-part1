"""
Creating Python Programs: Part 1

Write a Python program to find the addition and subtraction of two numbers.
Ask the user to input two numbers (num1 and num2). 
Given those two numbers, add them together to find the output. 
Also, subtract the two numbers to find the output.

"""

try:
    # Read user inputs
    num1 = int(input("Enter your first number: "))
    num2 = int(input("Enter your second number: "))
    # Addition output 
    print(f"Addition of given numbers: {num1 + num2}")
    # Subtraction output 
    print(f"Subtraction of given numbers: {num1 - num2}")

except ValueError:
    print("Error: Please enter valid integers only.")
