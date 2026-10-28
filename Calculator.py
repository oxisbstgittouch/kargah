
print("\n*******************************\n","Hello There!")
print("You can use this calculator for simple mathematic operations\n\n")

a = float(input("Enter your first number: "))
op = input("Enter the operation that u want to do: ")
b = float(input("Enter your second number: "))

if op=="+":
    print("Result is --->",a,"+",b,"=",a+b)
elif op=="-":
    print("Result is --->",a,"-",b,"=",a-b)
elif op=="*":
    print("Result is --->",a,"*",b,"=",a*b)
elif op=="/" and b!=0:
    print("Result is --->",a,"/",b,"=",a/b)
elif op=="%" and b!=0:
    print("Result is --->",a,"%",b,"=",a%b)
elif op=="^" or op=="**":
    print("Result is --->",a,"^",b,"=",a**b)
