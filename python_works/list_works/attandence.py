# h = holiday
# p = presnet
# l = leave

attendance = ["H","P","P","P","P","L","H","H","P","P","P","P","L","H"]

# company_total_number of working days

# total number of leave

# how many leave taken consecutively

working_days = 0

for a in attendance:

    if a != "H":

        working_days +=1

print("working days:",working_days)

leave = 0

for a in attendance:

       if a == "L":
            
            leave+=1

print("leave:",leave)
