a=100
b=5
#arithmetic operators
print("arithmetic operators")
print("addition",a+b)
print("subtraction",a-b)
print("multiplication",a*b)
print("division",a/b)
print("exponentiation",a**b)
print("remainder",a%b)
print("quotient",a//b)
#comparison operators
print("comparison operators")
print("a==b",a==b)
print("a!=b",a!=b)
print("a>b",a>b)
print("a<b",a<b)
print("a>=b",a>=b)
print("a<=b",a<=b)
#logical operator
print("logical operator")
x=True
y=False
print("x and y:",x and y)
print("x or y:",x or y)
print("not x:",not x )
print("not y:",not y)
#assignment operators
print("assignment operators")
p=5
print("initial p:",p)
p+=10
print("after p+=10:",p)
p-=1
print("after p-=10:",p)
p*=2
print("after p*2:",p)
p/=2
print("after p/2:",p)
#membership operator
print("membership operator")
name="arun choudhary"
print("'run' in name","run" in name)
print("'p' not in name ", 'p' not in name)
#identity operator
print("identity operator")
list1=[1,3,5]
list2=[1,3,5]
list3=list1
print("list1 is list2:",list1 is list2)
print("list1 is list3:",list1 is list3)
#bitwise operator
print("bitwise operator")
r=12
s=13
print("12&13",r & s)
print("12|13",r | s)
print("12^13",r ^ s)
print("~12",~r)
print("12<<2",r << 2)
print("12>>2",r >> 2)