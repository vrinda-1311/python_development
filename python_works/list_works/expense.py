# create a list expense [10000,12000,13000,14000]
# update 12000 as 12500
# display all expense
# display total expense
# dispaly higest expense
# diplay avg expense

expense = [10000,12000,13000,14000]

# update

expense[1] = 12500

print(expense)

#itearte

#indexing

# for i in range(len(expense)):

#     print(expense[i])


for e in expense:

    print(e)

# total

total_expense = 0

# for e in expense:

#     total_expense += e

# print(total_expense)


# for i in range(0,len(expense)):

#     total_expense += expense[i]

# print("total",  total_expense)

total_expense = sum(expense)

print(total_expense)


# avg

# for i in expense:

#     avg = total_expense /len(expense)

# print(avg)

avg_exp = total_expense / len(expense)

print("avg_exp",avg_exp)

# highest

higest_expense = max(expense)

print("higest_expense",higest_expense)
