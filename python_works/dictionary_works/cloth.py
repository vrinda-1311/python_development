product = {"code":123,"brand":"alen","price":12000,"offer":200}

if "offer" in product:

    product["offer"]+=500 # update

else:

    product["offer"] = 1000 # add

print(product)