year_path = "C:\\Users\\HP\\Desktop\\python development\\python_works\\file_operaions\\years.txt"

leap_path = "C:\\Users\\HP\\Desktop\\python development\\python_works\\file_operaions\\leap.year.txt"

year_refer = open(year_path,"r")
leap_year_ref = open(leap_path,"w")

leap_year = set()

for year in year_refer:

    year= int(year)

    if year % 100 == 0 and year% 400 == 0 or year%100!=0 and year%4==0:

        leap_year.add(year)

print(leap_year)

for year in leap_year:

    leap_year_ref.write( str(year)+"\n")