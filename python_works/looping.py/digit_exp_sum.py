#number = 1634

#digit_count = 3
#4**4 + 3**4 +6**4 +1**4 = 1634(amstrong number)

# set sum as 0
#loop
  #digit
  #exponent
  # add exponent with sum
  #remove last digit
  #display sum

number = 1634

length = (len(str(number)))

sum = 0

while(number!=0):

    digit = number %10

    exponent = digit ** length

    sum += exponent

    number = number // 10

print(sum)