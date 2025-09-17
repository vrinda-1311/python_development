def odd_even_count(number):

    odd_count = 0

    even_count = 0
    
    while(number!=0):

        digit = number % 10 

        if digit % 2 == 0:

            even_count+=1

        else:

            odd_count+=1

        number = number //10

    print(odd_count)
    print(even_count)

odd_even_count(123)