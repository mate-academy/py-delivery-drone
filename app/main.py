from typing import Optional, Union


class Cargo:
    def __init__(self, weight: Union[int, float]) -> None:
        self.weight = weight


class BaseRobot:
    def __init__(
        self,
        name: str,
        weight: Union[int, float],
        coords: Optional[list[Union[int, float]]] = None,
    ) -> None:
        self.name = name
        self.weight = weight
        self.coords = [0, 0] if coords is None else coords

    def go_forward(self, step: Union[int, float] = 1) -> None:
        self.coords[1] += step

    def go_back(self, step: Union[int, float] = 1) -> None:
        self.coords[1] -= step

    def go_right(self, step: Union[int, float] = 1) -> None:
        self.coords[0] += step

    def go_left(self, step: Union[int, float] = 1) -> None:
        self.coords[0] -= step

    def get_info(self) -> str:
        return f"Robot: {self.name}, Weight: {self.weight}"


class FlyingRobot(BaseRobot):
    def __init__(
        self,
        name: str,
        weight: Union[int, float],
        coords: Optional[list[Union[int, float]]] = None,
    ) -> None:
        if coords is None:
            resolved_coords = [0, 0, 0]
        elif len(coords) == 2:
            resolved_coords = [*coords, 0]
        else:
            resolved_coords = coords

        super().__init__(
            name=name,
            weight=weight,
            coords=resolved_coords,
        )

    def go_up(self, step: Union[int, float] = 1) -> None:
        self.coords[2] += step

    def go_down(self, step: Union[int, float] = 1) -> None:
        self.coords[2] -= step


class DeliveryDrone(FlyingRobot):
    def __init__(
        self,
        name: str,
        weight: Union[int, float],
        coords: Optional[list[Union[int, float]]] = None,
        max_load_weight: Union[int, float] = 0,
        current_load: Optional[Cargo] = None,
    ) -> None:
        super().__init__(name=name, weight=weight, coords=coords)
        self.max_load_weight = max_load_weight
        self.current_load = None
        if current_load is not None:
            self.hook_load(current_load)

    def hook_load(self, cargo: Cargo) -> None:
        if (
            self.current_load is None
            and cargo.weight <= self.max_load_weight
        ):
            self.current_load = cargo

    def unhook_load(self) -> None:
        self.current_load = None
        