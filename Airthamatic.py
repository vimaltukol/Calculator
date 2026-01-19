def addition(num1, num2):
    return num1 + num2

def subtraction(num1, num2):
    return num1 - num2

def multiplication(num1, num2):
    return num1 * num2

def division(num1, num2):
    if num2 == 0:
        return "Cannot divide by zero"
    return num1 / num2

if __name__ == "__main__":
    num1 = 10
    num2 = 5

    print("Addition:", addition(num1, num2))
    print("Subtraction:", subtraction(num1, num2))
    print("Multiplication:", multiplication(num1, num2))
    print("Division:", division(num1, num2))
