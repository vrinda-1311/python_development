File_path = "C:\\Users\\HP\\Desktop\\python development\\python_works\\file_operaions\\greeting.txt"

fw = open(File_path,"w")

greetings_list = ["Good Morning","Good Afternoon","Good Evening"]

for g in greetings_list:

    fw.write(g+"\n")