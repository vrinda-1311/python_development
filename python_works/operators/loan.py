loan_amount = int(input("enter loan amount:"))

interest_rate = int(input("enter interset rate:"))

loan_tenure = int(input("enter tenure:"))

loan_tenure_monthly = loan_tenure *12

monthly_interest_rate = interest_rate / 12 * 100

EMI = loan_amount * monthly_interest_rate  * (1 + monthly_interest_rate) ** loan_tenure_monthly / ((1 + monthly_interest_rate) ** loan_tenure_monthly - 1)


print("EMI",EMI)

# total_payable = EMI * loan_tenure_monthly

# interest = total_payable - loan_amount

# print("EMI",EMI)

# print("total_payable",total_payable)

# print("interest",interest)