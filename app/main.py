class Cargo:
    def __init__(self, weight: float, destination: str) -> None:
        self.weight = weight
        self.destination = destination

    def deliver(self) -> None:
        print(f"Delivering cargo to {self.destination}.")


class Flying:
    def __init__(self, max_altitude: float) -> None:
        self.max_altitude = max_altitude

    def fly(self) -> None:
        print(f"Flying at altitude {self.max_altitude}.")


class DeliveryDrone(Cargo, Flying):
    def __init__(
        self, weight: float, destination: str, max_altitude: float
    ) -> None:
        Cargo.__init__(self, weight, destination)
        Flying.__init__(self, max_altitude)
