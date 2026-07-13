# -------------------------------------------------------
# Assignment: Object-Oriented Programming (OOP) Concepts
# -------------------------------------------------------

from abc import ABC, abstractmethod


# -------------------------------------------------------
# Class Creation + Encapsulation
# -------------------------------------------------------
class Student:
    def __init__(self, name, age, grade):
        self.name = name
        self.__age = age      # Private attribute
        self.grade = grade

    # Setter method
    def set_age(self, age):
        self.__age = age

    # Getter method
    def get_age(self):
        return self.__age

    # Display student information
    def display_info(self):
        print("Name:", self.name)
        print("Age:", self.get_age())
        print("Grade:", self.grade)


# -------------------------------------------------------
# Inheritance
# -------------------------------------------------------
class HighSchoolStudent(Student):
    def __init__(self, name, age, grade, grade_level):
        super().__init__(name, age, grade)
        self.grade_level = grade_level

    # Overriding display_info()
    def display_info(self):
        print("Name:", self.name)
        print("Age:", self.get_age())
        print("Grade:", self.grade)
        print("Grade Level:", self.grade_level)


# -------------------------------------------------------
# Polymorphism
# -------------------------------------------------------
def print_student_info(student):
    student.display_info()


# -------------------------------------------------------
# Abstraction
# -------------------------------------------------------
class Shape(ABC):

    @abstractmethod
    def calculate_area(self):
        pass


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def calculate_area(self):
        return 3.14 * self.radius * self.radius


class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def calculate_area(self):
        return self.length * self.width


# -------------------------------------------------------
# Testing the Program
# -------------------------------------------------------

print("========== Student ==========")
student1 = Student("Shantanu", 23, "A")
student1.display_info()

print("\nUpdating Age...")
student1.set_age(24)
student1.display_info()


print("\n========== High School Student ==========")
student2 = HighSchoolStudent("Rahul", 17, "A+", 12)
student2.display_info()


print("\n========== Polymorphism ==========")
print_student_info(student1)

print()

print_student_info(student2)


print("\n========== Abstraction ==========")
circle = Circle(5)
rectangle = Rectangle(8, 4)

print("Area of Circle:", circle.calculate_area())
print("Area of Rectangle:", rectangle.calculate_area())