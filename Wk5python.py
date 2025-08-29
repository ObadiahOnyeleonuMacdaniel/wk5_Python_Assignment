# Parent class
class Publication:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def info(self):
        return f"Publication: {self.title} by {self.author}"


# Child class (Book inherits from Publication)
class Book(Publication):
    def __init__(self, title, author, pages, price):
        super().__init__(title, author)  # Call parent constructor
        self.pages = pages
        self.__price = price  # private (encapsulation)

    def read(self):
        print(f"📖 You start reading '{self.title}' by {self.author}.")

    # Encapsulation: getter for price
    def get_price(self):
        return f"${self.__price:.2f}"

    # Polymorphism: override info()
    def info(self):
        return f"Book: '{self.title}' by {self.author}, {self.pages} pages"


# Create book objects
book1 = Book("1984", "George Orwell", 328, 15.99)
book2 = Book("The Hobbit", "J.R.R. Tolkien", 310, 12.50)

print(book1.info())   # Polymorphism in action
book1.read()
print("Price:", book1.get_price())

print()
print(book2.info())
book2.read()
print("Price:", book2.get_price())


class Vehicle:
    def move(self):
        print("The vehicle is moving...")

class Car(Vehicle):
    def move(self):
        print("🚗 Driving on the road")

class Plane(Vehicle):
    def move(self):
        print("✈️ Flying in the sky")

class Boat(Vehicle):
    def move(self):
        print("🚤 Sailing on the water")

# Create objects
vehicles = [Car(), Plane(), Boat()]

# Demonstrate polymorphism
for v in vehicles:
    v.move()
