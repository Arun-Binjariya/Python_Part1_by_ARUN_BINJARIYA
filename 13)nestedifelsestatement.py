""" nested if else statement
syntax
    if condition:
        #statement
        if condition:
            #statement
        else :
            #statement
    else :
        #statement
"""
a=80
if a>=50:
    print("pass")
    if a>=80:
        print("good result")
    else:
        print("normal result")
else:
    print("fail")
print("program ends")