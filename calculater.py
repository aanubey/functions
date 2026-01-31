def add(p,q):
    return p+q
def subtract(p,q):
    return p-q
def multiply(p,q):
    return p*q
def divide(p,q):
    return p/q
choice=int(input("please select an operation: 1.add 2.subtract 3.multiply 4.divide"))
num1=int(input("enter the first number:"))
num2=int(input("enter the second number:"))
if choice==1:
    print(num1,"+",num2,"=",add(num1,num2))
elif choice==2:
    print(num1,"-",num2,"=",subtract(num1,num2))
elif choice==3:
    print(num1,"*",num2,"=",multiply(num1,num2))
elif choice==4:
    print(num1,"/",num2,"=",divide(num1,num2))
else:
    print("invalid input")