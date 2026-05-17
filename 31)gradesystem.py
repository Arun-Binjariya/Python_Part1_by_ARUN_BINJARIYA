# program to calculate percentage of a student through 5 subjects .Take marks as input from user calculate garde based on score
maths=float(input("Enter the maths number: "))
science=float(input("Enter the science number: "))
hindi=float(input("Enter the hindi number: "))
chemistry=float(input("Enter the chemistry number: "))
english=float(input("Enter the english number: "))
total=maths+science+hindi+chemistry+english
percentage=(total/5)
print("percentage=",percentage,"%")
if percentage>=90:
    print("grade A")
elif percentage>=80:
    print("grade B")
elif percentage>=70:
    print("grade C")
elif percentage>=60:
    print("grade D")
elif percentage>=50:
    print("grade E")
else:
    print("Fail")