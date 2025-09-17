class student:

    id:int

    name:str

    course:str

    def set_student(self,id,name,course):

        self.id=id

        self.name= name

        self.course = course

    def display_student(self):

        print(self.id,self.name,self.course)

std_instance1=student()

std_instance2 = student()

std_instance1.set_student(321,"hanna","python")

std_instance1.display_student()