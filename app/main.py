from typing import Self


class Cargo:
    def __init__(self, weight: int) -> None:
        self.weight = weight


class BaseRobot:

    def __init__(self,
                 name: str,
                 weight: int,
                 coords: list | None = None) -> None:
        self.name = name
        self.weight = weight
        self.coords = coords if coords is not None else [0, 0]

    def go_forward(self, step: int = 1) -> Self:
        self.coords[1] += step
        return self

    def go_back(self, step: int = 1) -> Self:
        self.coords[1] -= step
        return self

    def go_left(self, step: int = 1) -> Self:
        self.coords[0] -= step
        return self

    def go_right(self, step: int = 1) -> Self:
        self.coords[0] += step
        return self

    def get_info(self) -> str:
        return f"Robot: {self.name}, Weight: {self.weight}"


class FlyingRobot(BaseRobot):

    def __init__(self,
                 name: str,
                 weight: int,
                 coords: list | None = None) -> None:
        super().__init__(name, weight)
        if coords is None:
            coords = [0, 0, 0]
        self.coords = coords

    def go_up(self, step: int = 1) -> Self:
        self.coords[2] += step
        return self

    def go_down(self, step: int = 1) -> Self:
        self.coords[2] -= step
        return self


class DeliveryDrone(FlyingRobot):
    def __init__(self,
                 name: str,
                 weight: int, max_load_weight: int,
                 current_load: Cargo, coords: list | None = None) -> None:
        super().__init__(name, weight, coords)
        self.max_load_weight = max_load_weight
        self.current_load = current_load

    def hook_load(self, cargo_weight: Cargo) -> Self:
        if (self.current_load is None
                and cargo_weight.weight <= self.max_load_weight):
            self.current_load = cargo_weight
        return self

    def unhook_load(self) -> Self:
        self.current_load = None
        return self
