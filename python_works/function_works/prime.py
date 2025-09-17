def is_prime(number):

    is_prime = True

    for i in range(2,number):
        
        if number % i == 0:

            is_prime= False
            
            break
        
    result = "true" if is_prime == True else "false"

    return result
        
print(is_prime(7))

           