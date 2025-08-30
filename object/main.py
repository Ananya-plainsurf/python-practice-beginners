from object import Car


def main():
    car1 = Car("tata", 2023, "black", False)
    car2 = Car("Nexon", 2024, "Gray", False)
    print(car1.modal)
    print(car1.color)
    car2.start_car()
    car1.stop_car()


if __name__ == "__main__":
    main()
