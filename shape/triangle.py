import math
from base import Shape, Point, Line

class Triangle(Shape):
    def __init__(self, p1: Point, p2: Point, p3: Point):
        vertices = [p1, p2, p3]
        edges = [
            Line(p1, p2),
            Line(p2, p3),
            Line(p3, p1)
        ]
        inner_angles: list[float] = []
        super().__init__(False, vertices, edges, inner_angles)
    def compute_area(self) -> float:
        a = self._edges[0].get_length()
        b = self._edges[1].get_length()
        c = self._edges[2].get_length()
        s = (a + b + c) / 2
        area = (s * (s - a) * (s - b) * (s - c)) ** 0.5
        return area
    def compute_inner_angles(self):
        a = self._edges[0].get_length()
        b = self._edges[1].get_length()
        c = self._edges[2].get_length()
        def law_of_cos(opposite, side1, side2):
            num = side1**2 + side2**2 - opposite**2
            den = 2 * side1 * side2
            if den == 0:
                return 0.0
            val = max(-1.0, min(1.0, num / den))
            return math.degrees(math.acos(val))
        angleA = law_of_cos(a, b, c)
        angleB = law_of_cos(b, a, c)
        angleC = law_of_cos(c, a, b)
        self._inner_angles = [angleA, angleB, angleC]
    def compute_perimeter(self) -> float:
        return sum(edge.get_length() for edge in self._edges)

class Isosceles(Triangle):
    def __init__(self, p1: Point, p2: Point, p3: Point):
        super().__init__(p1, p2, p3)
    def compute_area(self) -> float:
        return super().compute_area()

class Equilateral(Triangle):
    def __init__(self, p1: Point, p2: Point, p3: Point):
        super().__init__(p1, p2, p3)
        self.set_is_regular(True)
    def compute_area(self) -> float:
        side = self._edges[0].get_length()
        return (math.sqrt(3) / 4) * side * side
    def compute_inner_angles(self):
        self._inner_angles = [60.0, 60.0, 60.0]

class Scalene(Triangle):
    def __init__(self, p1: Point, p2: Point, p3: Point):
        super().__init__(p1, p2, p3)
    def compute_area(self) -> float:
        return super().compute_area()

class TriRectangle(Triangle):
    def __init__(self, p1: Point, p2: Point, p3: Point):
        super().__init__(p1, p2, p3)
    def compute_area(self) -> float:
        self.compute_inner_angles()
        self._inner_angles = [round(a, 6) for a in self._inner_angles]
        for angle in self._inner_angles:
            if abs(angle - 90.0) < 1e-6:
                return super().compute_area()
        return super().compute_area()
    def compute_inner_angles(self):
        super().compute_inner_angles()