file_path = "C:\\Users\\HP\\Desktop\\python development\\python_works\\file_operaions\\employes.csv"

fr = open(file_path,"r")

all_employess = []

for line in fr: 

    line = line.rstrip("\n")# remove \n form linee

    data = line.split(",") # split line as data 

    dictionary = {"id":data[0],"name":data[1],
                  "department":data[2],"salary":data[3], # make it as dictionary
                  "email":data[4],"location":data[5]}
    
    all_employess.append(dictionary)

print(all_employess)

names = [e.get("name") for e in all_employess]

# print(names)


max_sal = max(all_employess,key=lambda e:e.get("salary"))

print(max_sal)

ekm_employers = [e.get("name") for e in all_employess if e.get("location") == "ekm"]

print(ekm_employers)

min_sal = min(all_employess,key=lambda e:e.get("salary")).get("salary")

min_sal_employee = [ e.get("name")for e in all_employess if e.get("salary")==min_sal]

print(min_sal_employee)

