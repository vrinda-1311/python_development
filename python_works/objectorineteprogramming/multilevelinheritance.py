class Grandparent:

    def house(self):

        print("grand parent House")

class Parent (Grandparent):

    def car(self):

        print("parent swift car")

class Child (Parent):

    def bike(self):

        print("child bike nethod")
   
child_instance = Child()

child_instance.bike()

child_instance.car()

child_instance.house()