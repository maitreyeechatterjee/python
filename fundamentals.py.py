#add two numbers

num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))

total = num1 + num2

print(total)



#multiply two numbers
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

result = num1*num2
print(result)



#multiply two numbers and divide the sum by 10
def multiply_and_divide(a: int, b:int):
    return(a*b)/10

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

result = multiply_and_divide(num1, num2)
print(f"Result: {result}")



