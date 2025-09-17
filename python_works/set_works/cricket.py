sachin_friends = ["rahul","ganguly","yuvi","raina","zaheer","dhoni"]
dhoni_friends = ["rahul","ganguly","yuvi","raina","zaheer","kholi","sachin"]

st1 = set(sachin_friends)
st2 = set(dhoni_friends)

uni=st1.union(st2)

print(uni)

#display unique frnd of sachin

unique = st1.difference(st2)

print(unique)

mutual = st1.intersection(st2)

print(len(mutual))

