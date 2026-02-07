base=int(input("Enter the base number: "))
exponent=int(input("Enter the exponent: "))
result=1
for i in range(1, exponent):
    result=result*base
print("The result is: ", result)