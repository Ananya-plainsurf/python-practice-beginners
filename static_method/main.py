# Static methods = A method that belong to a class rather than any
# object from the class
# - usually used for general utility functions
#
# Instance method = Best for operations on instances of the class (objects)
# eg: employee = Employee("name","age")
#    <instance> of class <Employee>
#
# Static methods = Best for utility functions that do not need access to class data
# Employee.<some_function> <= direct calling


class Employee:
    def __init__(self, name, position):
        self.name = name
        self.position = position

    def get_info(self):
        return print(f"{self.name} = {self.position}")

    @staticmethod
    def is_valid_position(position):
        valid_position = ["Manager", "Cook", "Cashier", "Janitor"]
        return print(
            f"{position} is a valid position"
            if position in valid_position
            else f"{position} not a valid position"
        )


# instance start here --------------
employee1 = Employee("Ananya", "Cook")
employee2 = Employee("Bhaskar", "Janitor")
employee3 = Employee("Deboshmita", "manager")

employee1.get_info()
employee2.get_info()
employee3.get_info()

# instance end here -----------------

# static method starts here -------------

Employee.is_valid_position("Cook")
Employee.is_valid_position("cook")

# static method End here ------------
