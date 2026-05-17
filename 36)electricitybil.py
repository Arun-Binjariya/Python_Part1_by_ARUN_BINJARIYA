#calculate electricity bill
"""
first 100 units no charge
next 100 units 5 rupee
next 100 units 10 rupee
after that 15 rupee
"""
units=int(input("enter the number of units"))
total=0
if units<=100 :
    print("bill=",total)
elif 100 < units <= 200:
    total=(units-100)*5
    print("bill=",total)
elif 200 < units <= 300:
    total=100*5+(units-200)*10
    print("bill=",total)
else:
    total=100*10+100*5+(units-300)*15
    print("bill=",total)