#Calculator system that accepts and computes user input.
number1 = float(input("Please enter the first number: "))
number2 = float(input("Please enter the second number: "))
operator = input("Please the operator you want: ")

#Do the calculation based on the operator entered
if operator == '+':
    sum = number1 + number2
    print("The sum of your numbers is ", sum)
elif operator == '-':
    difference = number - number2
    print("The difference between the numbers is ", difference)
elif operator == '*':
    product = number1 * number2
    print("The product of the numbers is ", product)
elif operator == '/':
    quotient = number1 / number2
    print("The quotient the numbers is ", quotient)
else:
    print("Sorry, you entered invalid input.")