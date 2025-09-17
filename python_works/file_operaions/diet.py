file_path = "C:\\Users\\HP\\Desktop\\python development\\python_works\\file_operaions\\food_logs.csv"

fr = open(file_path,"r")

Food_logs = []

for line in fr:

    data = line.rstrip("\n").split(",")

    if len(data)>1:

        dictionary = {
            "date":data[0],
            "mealtype":data[1],
            "fooditem":data[2],
            "serving_size":data[3],
            "calories":data[4]
        }

        Food_logs.append(dictionary)

print(Food_logs)

# daily_summary
# {"2025-08-22":2400}

daily_summary = {}

for e in Food_logs:

    date = e.get("date")

    calories = int(e.get("calories"))

    if date in daily_summary:

        daily_summary[date]+=calories

    else:
        daily_summary[date]=calories

print(daily_summary)

max_calories = max(daily_summary,key=lambda e:e.get(int("calories")))

print(max_calories)



    

    