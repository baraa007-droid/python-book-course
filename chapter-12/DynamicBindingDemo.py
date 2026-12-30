# Chapter 12.5 - dynamic binding decides the method at runtime
class Student:
    def __str__(self):
        return "Student"

    def printStudent(self):
        print(self.__str__())


class GraduateStudent(Student):
    def __str__(self):
        return "Graduate Student"


a = Student()
b = GraduateStudent()
a.printStudent()
b.printStudent()
