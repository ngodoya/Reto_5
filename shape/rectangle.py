from base import Shape, Point, Line

class Rectangle(Shape):
    def __init__(self, width: float, height: float, origin: Point):
        x = origin.get_x()
        y = origin.get_y()
        v1 = origin
        v2 = Point(x + width, y)
        v3 = Point(x + width, y + height)
        v4 = Point(x, y + height)
        vertices = [v1, v2, v3, v4]
        edges = [
            Line(v1, v2),
            Line(v2, v3),
            Line(v3, v4),
            Line(v4, v1)
        ]
        inner_angles = [90.0, 90.0, 90.0, 90.0]
        is_regular = (abs(width - height) < 1e-9)
        super().__init__(is_regular, vertices, edges, inner_angles)
    def compute_area(self) -> float:
        width = self._edges[0].get_length()
        height = self._edges[1].get_length()
        return width * height
    def compute_perimeter(self) -> float:
        return 2 * (self._edges[0].get_length() + self._edges[1].get_length())
    def compute_inner_angles(self):
        self._inner_angles = [90.0, 90.0, 90.0, 90.0]

class Square(Rectangle):
    def __init__(self, side: float, origin: Point):
        super().__init__(side, side, origin)
        self.set_is_regular(True)
    def compute_area(self) -> float:
        side = self._edges[0].get_length()
        return side * side
    def compute_perimeter(self) -> float:
        return 4 * self._edges[0].get_length()