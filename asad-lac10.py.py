# Qno 1

#class Movie:
    #title = "The Creator"
    #director = "John wick"

    #def __init__(self, title="Unknown", director="Unknown"):
        #self.title = title
        #self.director = director

    #def show_details(self):
        #print(f"🎬 Movie Title: {self.title}")
        #print(f"🎥 Directed by: {self.director}")


#fav_movie = Movie("Oppenheimer", "Christopher Nolan")
#fav_movie.show_details()


# Qno 2

#class Rectangle:
    #def __init__(self, length=1.0, width=1.0):
        #self.length = length
        #self.width = width

    #def area(self):
        #area_val = self.length * self.width
        #print("📏 Area of Rectangle:", area_val)
        #return area_val

    #def perimeter(self):
        #peri_val = 2 * (self.length + self.width)
        #print("📐 Perimeter of Rectangle:", peri_val)
        #return peri_val

    #def display(self):
        #self.area()
        #self.perimeter()


#shape = Rectangle(8.0, 4.0)
#shape.display()


# Qno 3

#class Employee:
    #def __init__(self, name="Asad", salary=120000):
       # self.name = name
        #self.salary = salary

    #def apply_bonus(self, percent):
       # self.salary += (self.salary * percent / 100)
        #print(f"💰 {self.name}'s salary after {percent}% bonus: {self.salary}")

   # def show_salary(self):
       # print(f"💼 Current Salary of {self.name}: {self.salary}")


#emp1 = Employee("Asad", 150000)
#emp1.apply_bonus(20)
#emp1.show_salary()


# Qno 4

#class Calculator:
    #def add(self, a, b): return a + b
    #def sub(self, a, b): return a - b
    #def mul(self, a, b): return a * b
    #def div(self, a, b): return "❌ Cannot divide by zero" if b == 0 else a / b


#calc = Calculator()
#print("Addition:", calc.add(12, 6))
#print("Subtraction:", calc.sub(12, 6))
#print("Multiplication:", calc.mul(12, 6))
#print("Division:", calc.div(12, 6))
        
 
# Qno 5

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def result(self):
        if self.marks >= 40:
            print(f"🎯 {self.name} passed with {self.marks} marks.")
        else:
            print(f"❌ {self.name} failed with {self.marks} marks.")


std1 = Student("Asad", 85)
std2 = Student("Ali", 40)

std1.result()
std2.result()