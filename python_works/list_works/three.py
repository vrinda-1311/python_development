palindrom = []

armstrong = []

def is_palindrom(number):

    original = number

    reverse = 0

    while(number>0):

        digit = number % 10

        reverse= reverse* 10+digit

        number = number //10

    return(original==reverse)
    
        
arr =[153,151,1634,1771,2322]

for num in arr:

    if is_palindrom(num):

        palindrom.append(num)
        
        print(palindrom)
    

def is_armstrong(number):

    digit_count=len(str(number))

    original = number

    sum = 0

    while (number!=0):

        digit = number% 10

        expo = digit ** digit_count

        sum += expo

        number ==  number//10

    return sum == original
    
arr =[153,151,1634,1771,2322]

for num in arr:

    if is_armstrong(num):

        armstrong.append(num)

        print(armstrong)

