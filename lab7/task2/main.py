from models import Vehicle, Car, Motorcycle


def main():
    vehicle = Vehicle("Generic", 120, "Gasoline")
    car = Car("Toyota", 180, "Petrol", 4)
    bike = Motorcycle("Yamaha", 220, "Petrol", False)

    vehicles = [vehicle, car, bike]

    for v in vehicles:
        print(v)
        print(v.info())
        print(v.move())
        print("-" * 20)

    print(car.honk())
    print(bike.wheelie())


if __name__ == "__main__":
    main()