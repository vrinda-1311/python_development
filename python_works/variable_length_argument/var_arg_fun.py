# def display_person_details(*args):

#     print(args)

#     name = args[0]

#     address = args[1]

#     print(name)
#     print(address)


# display_person_details("james","street1","uk","london")


def display_student_details(**kwargs): #kwargs{"roll":415,"name"}

    print(kwargs)

display_student_details(roll=2314,name="tom",place="london")