# one child class acquiring methods and attributes from one parent classs

class Parent:

    def car(self):

        print("parent swift car")

    def bike (self):

        print("parent passion pro")

class child(Parent):

    def bike(self):

        print("chid triumph bike")

child_instance = child()

child_instance.bike()

child_instance.car()