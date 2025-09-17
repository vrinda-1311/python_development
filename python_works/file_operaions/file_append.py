file_path = "C:\\Users\\HP\\Desktop\\python development\\python_works\\file_operaions\\greeting.txt"

fa = open(file_path,"a")

food_items =["idly","tea","dosa"]

for items in food_items:

    fa.write(items+"\n")