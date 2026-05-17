side1=int(input("side1"))
side2=int(input("side2"))
side3=int(input("side3"))
if side1==side2==side3:
    print("equilateral triangle")
elif side1==side2 or side1==side3 or side2==side3:
    print("isosceles triangle")
else:
    print("scalene triangle")