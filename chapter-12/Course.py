# Chapter 12.9 - the Course class (composition: a list of students)
class Course:
    def __init__(self, courseName):
        self.__courseName = courseName
        self.__students = []

    def addStudent(self, student):
        self.__students.append(student)

    def dropStudent(self, student):
        if student in self.__students:
            self.__students.remove(student)

    def getStudents(self):
        return self.__students

    def getNumberOfStudents(self):
        return len(self.__students)

    def getCourseName(self):
        return self.__courseName
