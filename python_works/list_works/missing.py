lst = [1,2,4]

for i in range(0,len(lst)-1):

    j = i + 1

    differnce = lst[j]-lst[i]

    if differnce != 1:

        print(lst[i]+1,"is missing")

        break