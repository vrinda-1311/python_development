 # step 1: set sum as 0
#step 2:loop
     #extract last digit
     #add last digit with sum
     #remove last digit
#print sum


number = 174

sum = 0

while(number!=0):# 174!=0 17!=0 1!=0

    last_digit = number % 10 #174%10 =4 17 % 10= 7 1%10=1

    sum+=last_digit #0+4+7+1

    number = number // 10 #174 //10=17 17//10=1 1//10=0

print(sum)

