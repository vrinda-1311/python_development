year = int(input("enter a year:"))

#if year % 4 == 0 and year % 100 != 0 or year % 400 == 0 :
    #print(year,"is leap year")

#else:
    #print(year,"not a leap year")

if (year % 100 == 0 and  year % 400 == 0) or (year % 100 != 0 and year % 4 ==0):
    print(year,"is a leap year")

else :
    print(year,"is not a leap year")