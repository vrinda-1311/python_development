# create a function max_odd_number with one para [num]
#that will return largest odd number from num

def max_odd_number(num):

    while(num!=0):

        digit = num % 10

        if digit % 2!=0:

            print(num)

            break
        num = num // 10

max_odd_number(124379)