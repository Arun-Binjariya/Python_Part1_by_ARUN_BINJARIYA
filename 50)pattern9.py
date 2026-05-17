"""
  *
  *
*****
  *
  *
"""
n=int(input("enter n "))
m=int(input("enter m "))
for i in range(1,n+1):
    for j in range(1,m+1):
        if i==n//2+1 or j==m//2+1:
            print("*",end="")
        else:
            print(" ",end="")
    print()