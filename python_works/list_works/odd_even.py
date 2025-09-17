# create a new array odd_arr and even-arr

arr = [1,10,11,12,34,35]

even_list = []

odd_list = []

for num in arr:

    if num % 2 ==0:

        even_list.append(num)

    else:
        odd_list.append(num)

print(even_list)
print(odd_list)
