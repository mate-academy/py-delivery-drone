class Vehicle:
    def __init__(self, brand: str, max_speed: int) -> None:
        self.brand = brand
        self.max_speed = max_speed

    def drive(self) -> None:
        print(f"{self.brand} is driving at {self.max_speed} km/h")


class Aircraft:
    def __init__(self, brand: str, max_altitude: int) -> None:
        self.brand = brand
        self.max_altitude = max_altitude

    def fly(self) -> None:
        print(f"{self.brand} is flying at {self.max_altitude} m")


class DeliveryDrone(Vehicle, Aircraft):
    def __init__(
        self, brand: str, max_speed: int, max_altitude: int
    ) -> None:
        Vehicle.__init__(self, brand, max_speed)
        Aircraft.__init__(self, brand, max_altitude)
