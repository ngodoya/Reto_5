class Point():
    def __init__(self, _x: float, _y: float) -> None:
        self._x = _x
        self._y = _y
    def get_x(self) -> float:
        return self._x
    def get_y(self) -> float:
        return self._y
    def set_x(self, _x: float) -> None:
        self._x = _x
    def set_y(self, _y: float) -> None:
        self._y = _y
    def compute_distance(self, point: "Point") -> float:
        return ((self._x - point.get_x())**2 + (self._y - point.get_y())**2)**0.5

class Line():
    def __init__(self, _start_point: "Point", _end_point: "Point"):
        self._start_point = _start_point
        self._end_point = _end_point
        self._length = self._start_point.compute_distance(self._end_point)
    def get_start_point(self) -> "Point":
        return self._start_point
    def get_end_point(self) -> "Point":
        return self._end_point
    def get_length(self) -> float:
        return self._length
    def set_start_point(self, point: "Point") -> None:
        self._start_point = point
        self._length = self._start_point.compute_distance(self._end_point)
    def set_end_point(self, point: "Point") -> None:
        self._end_point = point
        self._length = self._start_point.compute_distance(self._end_point)

class Shape():
    def __init__(self, _is_regular: bool, _vertices: list[Point], _edges: list[Line], _inner_angles: list[float]) -> None:
        self._is_regular = _is_regular
        self._vertices = _vertices
        self._edges = _edges
        self._inner_angles = _inner_angles
    def get_is_regular(self) -> bool:
        return self._is_regular
    def set_is_regular(self, val: bool) -> None:
        self._is_regular = val
    def get_vertices(self) -> list[Point]:
        return self._vertices
    def set_vertices(self, vertices: list[Point]) -> None:
        self._vertices = vertices
    def get_edges(self) -> list[Line]:
        return self._edges
    def set_edges(self, edges: list[Line]) -> None:
        self._edges = edges
    def get_inner_angles(self) -> list[float]:
        return self._inner_angles
    def set_inner_angles(self, angles: list[float]) -> None:
        self._inner_angles = angles
    def compute_area(self) -> float:
        raise NotImplementedError("Subclases deben implementar compute_area()")
    def compute_perimeter(self) -> float:
        return sum(edge.get_length() for edge in self._edges)
    def compute_inner_angles(self):
        raise NotImplementedError("Subclases deben implementar compute_inner_angles()")