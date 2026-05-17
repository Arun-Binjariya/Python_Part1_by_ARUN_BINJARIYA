"""
*****
*  *
* *
**
*
"""
n=int(input("enter no.:"))
for i in range(1,n+1):
    for j in range(0,n-i+1):
        if j==0 or j==n-i or i==1:
            print("*",end="")
        else:
            print(" ",end="")
    print()

