def is_palindrom(number):
    
    original = number

    reverse = 0

    while (number>0):

        digit = number % 10

        reverse = reverse * 10 + digit

        number = number // 10

    result = "True" if original == reverse else "False"

    return result

print(is_palindrom(121))