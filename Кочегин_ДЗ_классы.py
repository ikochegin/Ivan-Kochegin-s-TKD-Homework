#Задание 1.
#Создайте класс Book с атрибутами title, author и year. 
#Добавьте метод get_age(), который возвращает количество лет с момента публикации книги. 
#Создайте несколько экземпляров класса и выведите информацию о них.

class Book():
    def __init__(self, title, author, year):
        self.title = title  
        self.author = author
        self.year = year  
    def get_age(self):
        amount_years = 2026 - self.year
        return amount_years

book1 = Book("Dune", "Frank Herbert", 1965)
book2 = Book("Alice's Adventures in Wonderland", "Lewis Carroll", 1865)
book3 = Book("Jane Eyre", "Charlotte Brontë", 1847)

for book in [book1, book2, book3]:
    print("Title:", book.title)
    print("Author:", book.author)
    print("Year:", book.year)
    print("Age:", book.get_age(), "years")
    print()

#Задание 2.
#Ресторан: создайте класс с именем Restaurant. 
#Метод __init__() класса Restaurant должен содержать два атрибута: restaurant_name и cuisine_type. 
#Создайте метод describe_restaurant(), который выводит два атрибута, и метод open_restaurant(), 
#который выводит сообщение о том, что ресторан открыт.

class Restaraunt():
    def __init__(self, restaraunt_name, cuisine_type):
        self.restaraunt_name = restaraunt_name
        self.cuisine_type = cuisine_type
    def describe_restaurant(self):
        print(f"Restaraunt name: {self.restaraunt_name}, cuisine type: {self.cuisine_type}")
    def open_restaurant(self):
        print(f"Restaraunt {self.restaraunt_name} is open")

rest1 = Restaraunt("Swag", "French")
rest2 = Restaraunt("Aura", "Asian")
rest3 = Restaraunt("Ciao", "Italian")

for rest in [rest1, rest2, rest3]:
    rest.describe_restaurant()
    rest.open_restaurant()
    print()

#Задание 3.
#Создайте класс Shape с методом area(). Затем создайте классы Rectangle и Circle, 
#которые наследуются от Shape и реализуют метод area() для расчета площади прямоугольника и круга соответственно. 
#Создайте несколько объектов каждого класса и выведите их площади.

class Shape():
    def area(self):
        pass
class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width
    def area(self):
        rec_area = self.length * self.width
        return rec_area
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        circ_area = 3.14 * self.radius ** 2
        return circ_area

rectangle1 = Rectangle(5, 3)
rectangle2 = Rectangle(10, 4)
rectangle3 = Rectangle(7, 2)

circle1 = Circle(3)
circle2 = Circle(5)
circle3 = Circle(7)

for rectangle in [rectangle1, rectangle2, rectangle3]:
    print("Rectangle area:", rectangle.area())
for circle in [circle1, circle2, circle3]:
    print("Circle area:", circle.area())