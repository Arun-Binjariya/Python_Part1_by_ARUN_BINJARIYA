#swap two numbers
#method 1
num1=float(input("Enter num1: "))
num2=float(input("Enter num2: "))
print("initial value is",num1,num2)
num1,num2=num2,num1
print("final value is",num1,num2)
#method 2
n1=float(input("Enter n1: "))
n2=float(input("Enter n2: "))
print("initial value is",n1,n2)
temp=n1
n1=n2
n2=temp
print("final value is",n1,n2)
#method 3 addition subtraction
x=int(input("Enter x: "))
y=int(input("Enter y: "))
print("initial value is",x,y)
x=x+y
y=x-y
x=x-y
print("final value is",x,y)
#method 4 multiply divide
p=int(input("Enter p: "))
q=int(input("Enter q: "))
print("initial value is",p,q)
p=p*q
q=p/q
p=p/q
print("final value is",p,q)
#method 5 xor swap
r=int(input("Enter r: "))
s=int(input("Enter s: "))
print("initial value is",r,s)
r=r^s
s=r^s
r=r^s
print("final value is",r,s)