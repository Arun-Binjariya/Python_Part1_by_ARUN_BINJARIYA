#check whether a year is leap year or not
year=int(input("Enter the year"))
if year % 4 == 0 and year % 100 != 0 or year % 400 == 0:
    print("The year %0.0f is leap year"%year)
else:
    print("The year %0.0f is not leap year"%year)