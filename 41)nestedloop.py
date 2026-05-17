"""
nested loop
syntax
    for loop:
        for loop:
            #statement_inner
        #statement_outer
"""
for i in range(1,4):
    for j in range(1,i+1):
        print(j,end=" ")
    print()