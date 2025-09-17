# write a pgm to find factorial of a number
# 3 (1*2*3)

num = int(input("enter number:"))

fact = 1

for i in range(1,num+1):

    fact = fact * i

print(fact)