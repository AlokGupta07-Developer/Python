# Take two numbers as input, convert them to integers, and print their sum and the data type of the result.

num1 = input("Enter the first number- ")
num2 = input("Enter the second number- ")

print(type(num1))
print(type(num2))

convert1 = int(num1)
convert2 = int(num2)

print("After converting into integers")
print(type(convert1))
print(type(convert2))
print("The sum of two number is: ", convert1 + convert2)