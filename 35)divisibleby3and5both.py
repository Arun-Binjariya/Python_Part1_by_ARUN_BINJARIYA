num=int(input("enter the number"))
if num%3==0 :
    if num%5==0 :
        print("the number is divisible by 3 and 5 both")
    else:
        print("the number is divisible by 3 but not 5")
elif num%5==0 :
    print("the number is divisible by 5 but not 3")
else:
    print("the number is not divisible by 3 and 5")