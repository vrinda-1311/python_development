class Student:
    school_name = "ABC"

    def __init__(self,roll,name,total):
        
        self.roll = roll

        self.name = name

        self.total = total

    @classmethod
    def update_school_name(cls,new_school_name):

        cls.school_name = new_school_name
 
        print(cls.school_name)

    @staticmethod
    def is_pass(total):

        return True if total> 130 else False
    
Student_instance1 = Student(1013,"hanna",135)

Student_instance2 = Student(1014,"tiya",129)

Student.update_school_name ('sn')

print(Student.is_pass(Student_instance1.total))

print(Student.is_pass(Student_instance2.total))

