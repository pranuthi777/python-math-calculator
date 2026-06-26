#maths calculator 
print("===Math Calculator===")
num1 = float(input("Enter your first number: "))
operator = input("Enter an operator (+, -, *, /): ")
num2 = float(input("Enter the second number: "))

if operator == "+":
    result = num1 + num2

elif operator == "-":
    result = num1 - num2

elif operator == "*":
    result = num1 * num2

elif operator == "/":
    if num2 == 0:
        print("Cannot divide by zero.")
    else:
        result = num1 / num2

print(result)