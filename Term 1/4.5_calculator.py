def add(num1, num2):
    return num1+num2
def subtract(num1, num2):
    return num1-num2
def divide(num1, num2):
    return num1/num2
def multiply(num1, num2):
    return num1*num2
def main():
    num1 = float(input("Input number 1: "))
    num2 = float(input("Input number 2: "))
    divisor = input("Do you add (+), subtract (-), multiply (*), or divide (/): ")
    if divisor == "+":
        return add(num1,num2)
    if divisor == "-":
        return subtract(num1,num2)
    if divisor == "*":
        return multiply(num1,num2)
    if divisor == "/":
        return divide(num1,num2)
        
print(main())