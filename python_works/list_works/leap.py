year=[1900,1901,1991,1992,1993,1994,2000,2024,2021,2011]

for i in range(0,len(year)):

    if year[i]% 100 ==0 and year[i]%400 ==0 or+ year[i]%100 !=0 and year[i]% 4 == 0:
        
     print(year[i])