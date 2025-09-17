# def sum_of_n(num):

#     if num == 0:

#         return 0
    
#     return num+sum_of_n(num-1)

# print(sum_of_n(5))

# # 1+2+3+4+5

def sum_n(n):

    if n == 0:

        return 0
    
    return n %10+sum_n(n//10)


print(sum_n(123))