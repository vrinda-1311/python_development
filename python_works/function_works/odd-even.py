#create a function odd_even with one parameter num
#function return odd if num is odd else return even

def odd_even(num):

    return f"{num} is even" if num % 2==0 else f"{num} is odd"

print(odd_even(7))