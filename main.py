#Write a program to create a parent class Person 
# (attributes - name, id number) with a method display to display the attributes. 
# Next, create a child class Employee (attributes - name, id number, salary, post). 
# Access the attributes of parent class in child class. 
# Then, create an object for child class and call the display method to 
# display the name and id number.

class Person:
    def __init__(self, name, id_num):
        self.name = name
        self.id_num = id_num
    def display(self):
        print("My name is", self.name, "and my id number is", self.id_num, ". My salary is",  self.salary, "and my post is", self.post)
class Employee(Person):
    def __init__(self,  name, id_num, salary, post):
        self.salary = salary
        self.post = post
        Person.__init__(self, name, id_num)

a = Employee("Priyangaa", "151342604", "£300,000", "Neurologist")
a.display()