num=int(input("enter number:"))
a=0
b=1
if num<=0:
    print("num must be positive")
elif num==1:
    print(a)
else:
    for i in range(2,num+1):
        print(a)
        c=a+b
        a=b
        b=c
    print()