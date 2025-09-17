# bill_amount => read bill amount

# dines_count => read dines count

# calculate tip as 12% of bill_amount

# add 8 % of gst along with bill amount

# calculate total amount and individual split

bill_amount = int(input("enter bill amount"))

dines_count = int(input("enetr dines count"))

gst = (8/100)*bill_amount

tip = (12/100)*bill_amount

total_amount = bill_amount + gst + tip

individual_split = total_amount / dines_count

print(total_amount,"total amount")

print(individual_split,"individual split")