# method overloading

# class Calculator:

#     def add(self,num1,num2):

#         print(num1+num2)

#     def add(self,num1,num2,num3):

#         print(num1+num2)

#     def add(self,num1,num2,num3,num4):

#         print(num1+num2)

# Calculator_instance = Calculator()

# Calculator_instance.add(10,20,30,40)

# this is not applicable because pythom is interpreter so only ecxecute the last line so insted of this we use *arg


def add_num(*args):

    print(sum(args))

add_num (10,20,30)

add_num(10,302,389230)

# ***********

class Operations:

    def add(self,*args):

        print(sum(args))

Operations_instance = Operations()

Operations_instance.add(10,20)
Operations_instance.add(10,20,30)

