File_path = "C:\\Users\\HP\\Desktop\\python development\\python_works\\file_operaions\\word.txt"

fw = open(File_path,"w")

words =["hello","hai","racecar","pangram","madam"]

for w in words:
    
     if w==w[::-1]:
          
          fw.write(w+"\n")

    


