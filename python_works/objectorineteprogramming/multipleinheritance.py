class Father ():

    def cricket_skills(self):

        print("father cricket  skills")

class Mother():

    def cooking_skills(self):

        print("mother cooking skills")

class Child (Mother,Father):

    def learning_skills(self):

        print("child learning skills")

Child_instance = Child()

Child_instance.learning_skills()

Child_instance.cooking_skills()

Child_instance.cricket_skills()