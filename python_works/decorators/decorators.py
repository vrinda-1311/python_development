def swap_dec(fun):

    def wrapper(n1,n2):

        if n1<n2:

            (n1,n2) =(n2,n1)

        return fun(n1,n2)
    
    return wrapper

@swap_dec
def sub(n1,n2):

    return n1-n2

@swap_dec
def div(n1,n2):

    return n1/n2

print(sub(5,10))

print(div(5,10))

