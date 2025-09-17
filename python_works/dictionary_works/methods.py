fruits = {"a":"apple","b":"bannana","c":"cherry","d":"dragon-fruits"}

print(fruits.get("d"))

# remove = fruits.pop("c")

# print(fruits)

# for k in fruits.keys():

#     print(k)

# for v in fruits.values():

#     print(v)

for k,v in fruits.items():

    print(k,v)

fruits.update(o="orange")

print(fruits)