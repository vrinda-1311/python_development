#read number

#set is_prime as true

#loop
  #chk i is divisor of number


number = int(input("enter a number")) #4

is_prime = True

for i in range(2,number): # [2,3]

    if number % i == 0:  # 4 % 2

        is_prime = False 

        break

#if is_prime == True:

    #print(f"{number},is prime number")

result = "prime number" if is_prime == True else "not a prime number"

print(result)

