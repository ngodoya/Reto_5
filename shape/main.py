from base import Point, Line, Shape
from rectangle import Rectangle, Square
from triangle import Triangle, Isosceles, Equilateral, Scalene, TriRectangle
if __name__ == "__main__":
    p1 = Point(0, 0)
    p2 = Point(4, 0)
    p3 = Point(4, 3)
    triangle = Triangle(p1, p2, p3)
    print("Triangle area:", triangle.compute_area())
    print("Triangle perimeter:", triangle.compute_perimeter())
    triangle.compute_inner_angles()
    print("Triangle inner angles:", triangle.get_inner_angles())

    square_origin = Point(0, 0)
    square = Square(5, square_origin)
    print("Square area:", square.compute_area())
    print("Square perimeter:", square.compute_perimeter())