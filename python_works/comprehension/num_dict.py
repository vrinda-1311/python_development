arr = [6,7,8,9,10]

# {6:36,7:49,8:64...}

square_dict = {num:num**2 for num in arr}

print(square_dict)

orders = ["tea","dosa","ghee-roast","tea","cofee","tea","idly","dosa"]

count = {o:orders.count(o) for o in orders}

print(count)