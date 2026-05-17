"""while true
syntax
    while true:
        #statement
"""
while True:
    num1=int(input("enter num1"))
    num2=int(input("enter num2"))
    print(num1,num2)
    repeat=input("enter yes or no")
    if repeat=="no" or repeat=="NO" or repeat=="No":
        break