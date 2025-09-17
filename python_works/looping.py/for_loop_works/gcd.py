num1 = int(input("enter a number1:")) #8

num2 = int(input("enter a number2:")) #72

limit = min(num1,num2)#8

for i in range(1,limit+1): # i= [1,2,3,4,5,6,7,8]

    if num1 % i == 0 and num2 % i == 0 :  #8%4 == 0 and  72%2 == 0

        gcd = i

print(gcd)