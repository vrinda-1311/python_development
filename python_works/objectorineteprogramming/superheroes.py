class superheros:

    name:str

    super_power = str

    universe = str 

    def set_superheroes(self,name,super_power,universe):

        self.name = name

        self.super_power = super_power

        self.universe = universe

    def display_hero(self):

        print(self.name,self.super_power,self.universe)

batman_instance = superheros()

batman_instance.set_superheroes("batman","fly,run","dc")

batman_instance.display_hero()





