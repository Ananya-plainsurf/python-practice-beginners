# Magic methods = Dunder methods (double underscore) __init__, __str__
# __eq__
# They are automatically called by many of Python's built-in operations.
# They allow developers to define or customize the behavior of objects
#


class Book:

    def __init__(self, name, author, num_pages):
        self.name = name
        self.author = author
        self.num_pages = num_pages

    def __str__(self):
        return f"'{self.name}' by {self.author}"

    def __eq__(self, other):
        return self.name == other.name and self.author == other.author

    def __lt__(self, other):
        return self.num_pages < other.num_pages

    def __getitem__(self, key):
        if key == "name":
            return self.name
        elif key == "author":
            return self.author
        elif key == "num_pages":
            return self.num_pages
        else:
            return f"{key} is not available"


book1 = Book("Site", "J.k.xyz", 234)
book4 = Book("Site", "J.k.xyz", 234)
book2 = Book("The Alchemist", "Paulo Coelho", 654)
book3 = Book("To Kill a Mockingbird", "Harper Lee", 563)

# print(book1)
# print(book1 == book4)
# print(book1 == book3)
# print(book1 < book2)
# print(book1 < book4)

print(book1["name"])
print(book1["title"])
