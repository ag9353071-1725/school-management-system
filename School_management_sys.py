#School Management System
class person:  #parent class
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def show(self):
        print("Name of person is ",self.name)
        print("age of person is",self.age)

class student(person): #child class(1) inherit parent class
    def __init__(self,name,age,course):
        self.course=course
        super().__init__(name,age)

    def show(self):
        super().show()
        print("course is",self.course)

class Teacher(person):#child class(2) inherit parent class
    def __init__(self,name,age,subject):
        super().__init__(name,age)
        self.subject=subject
    def show(self):
        super().show()
        print("Subject is ",self.subject)


class principal(person):#child class(3) inherit parent class
    def __init__(self,name,age,experience):
        self.experience=experience
        super().__init__(name,age)

    def show(self):
        super().show()
        print("experience is ",self.experience)

class school:
    def __init__(self,school_name):
        self.school_name=school_name
    

    def welcome(self):
        print("welcome to ",self.school_name)


#objects
s1=student("Aman",22,"python")
t1=Teacher("Rahul",40,"Math")
p1=principal("Sharma sir",50,"20 years")
sc1=school("ABC School")

s1.show()
t1.show()
p1.show()
sc1.welcome()