class Car:
    def __init__(self, modal, year, color, for_sale):
        self.modal = modal
        self.year = year
        self.color = color
        self.for_sale = for_sale

    def start_car(self):
        return print(f"{self.modal} has started")

    def stop_car(self):
        return print(f"{self.modal} has stopped")
