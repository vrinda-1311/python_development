from random import randint

target = randint(1,10)

count = 0

while True:

    number = int(input("guess the number:"))

    if number == target:

        print("congrats")

        break

    count = count+1

print( "count",count)





