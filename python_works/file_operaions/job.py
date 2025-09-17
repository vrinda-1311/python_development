file_path = "C:\\Users\\HP\\Desktop\\python development\\python_works\\file_operaions\\job_posting.csv"

fr = open(file_path,"r")

job_posting = []

for line in fr:

    data = line.rstrip("\n").split(",")

    dictionary = {
        "id":data[0],
        "companyname":data[1],
        "role":data[2],
        "location":data[3],
        "time":data[4],
        "salary":data[5],
        "date":data[6]
    }

    job_posting.append(dictionary) 

print(job_posting)

kochi_location = [e.get("companyname") for e in job_posting if e.get("location").lower() == "kochi".lower()]

print(kochi_location)

