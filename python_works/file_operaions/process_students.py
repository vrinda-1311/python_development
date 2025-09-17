all_students_path = "C:\\Users\\HP\\Desktop\\python development\\python_works\\file_operaions\\all_students.txt"

failed_students_path = "C:\\Users\\HP\\Desktop\\python development\\python_works\\file_operaions\\failed_students.txt"

passed_students_path = "C:\\Users\\HP\\Desktop\\python development\\python_works\\file_operaions\\passed_students.txt"

f_all_students = open(all_students_path,"r")
f_failed_students = open(failed_students_path,"r")
f_passed_students = open(passed_students_path,"w")

all_students_set = set()
failed_students_set = set()

for name in f_all_students:

    all_students_set.add(name.rstrip("\n"))

print(all_students_set)

for name in f_failed_students:

    failed_students_set.add(name.rstrip("\n"))

print(failed_students_set)

passed_students_set =  all_students_set.difference(failed_students_set)

print(passed_students_set)

for name in passed_students_set:

     f_passed_students.write(name+"\n")
                            
