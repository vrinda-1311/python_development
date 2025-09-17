class Animal:

    def sound(self):

        print("animal sound method")

class Cat(Animal): # is a

    def sound(self):

        super().sound()

        print("cat sound meow")

cat_instance = Cat()
cat_instance.sound()