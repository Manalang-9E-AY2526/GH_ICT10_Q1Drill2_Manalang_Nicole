# Working with Numbers

from pyscript import display, document


# Addition
# Adds the first number and second number.
def adding_numbers(e):

    document.getElementById('result').innerHTML = ""

    number1 = float(document.getElementById('num1').value)
    number2 = float(document.getElementById('num2').value)

    sum_result = number1 + number2

    display(f'The sum of {number1} and {number2} is {sum_result}', target='result')


# Subtraction
# Subtracts the second number from the first number.
def subtracting_numbers(e):

    document.getElementById('result').innerHTML = ""

    number1 = float(document.getElementById('num1').value)
    number2 = float(document.getElementById('num2').value)

    difference = number1 - number2

    display(f'The difference of {number1} and {number2} is {difference}', target='result')


# Multiplication
# Multiplies the first number and second number.
def multiplying_numbers(e):

    document.getElementById('result').innerHTML = ""

    number1 = float(document.getElementById('num1').value)
    number2 = float(document.getElementById('num2').value)

    product = number1 * number2

    display(f'The product of {number1} and {number2} is {product}', target='result')


# Division
# Divides the first number by the second number.
def dividing_numbers(e):

    document.getElementById('result').innerHTML = ""

    number1 = float(document.getElementById('num1').value)
    number2 = float(document.getElementById('num2').value)

    quotient = number1 / number2

    display(f'The quotient of {number1} and {number2} is {quotient}', target='result')


# Modulus
# Finds the remainder after division.
def modulus(e):

    document.getElementById('result').innerHTML = ""

    number1 = float(document.getElementById('num1').value)
    number2 = float(document.getElementById('num2').value)

    remainder = number1 % number2

    display(f'The remainder of {number1} and {number2} is {remainder}', target='result')


# Floor Division
# Divides the numbers and gives the whole-number quotient.
def floor_division(e):

    document.getElementById('result').innerHTML = ""

    number1 = float(document.getElementById('num1').value)
    number2 = float(document.getElementById('num2').value)

    floor_result = number1 // number2

    display(f'The floor division of {number1} and {number2} is {floor_result}', target='result')


# Exponent
# Raises the first number to the power of the second number.
def exponent(e):

    document.getElementById('result').innerHTML = ""

    number1 = float(document.getElementById('num1').value)
    number2 = float(document.getElementById('num2').value)

    exponent_result = number1 ** number2

    display(f'{number1} raised to the power of {number2} is {exponent_result}', target='result')