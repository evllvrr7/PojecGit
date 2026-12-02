# -*- coding: utf-8 -*-
from abc import ABC, abstractmethod
import math

class ShapeVisitor(ABC):
    """Общий интерфейс посетителя"""
    
    @abstractmethod
    def visit_circle(self, circle):
        pass

    @abstractmethod
    def visit_square(self, square):
        pass

class Shape(ABC):
    """Общий интерфейс фигуры"""
    
    @abstractmethod
    def accept(self, visitor: ShapeVisitor):
        pass

class Circle(Shape):
    def __init__(self, radius: float):
        self.radius = radius

    def accept(self, visitor: ShapeVisitor):
        # Ключевой момент: фигура "принимает" посетителя,
        # вызывая соответствующий метод у посетителя и передавая себя (self)
        visitor.visit_circle(self)


class Square(Shape):
    def __init__(self, side: float):
        self.side = side

    def accept(self, visitor: ShapeVisitor):
        visitor.visit_square(self)


class AreaCalculator(ShapeVisitor):
    """Посетитель №1: Считает площадь фигур"""
    
    def visit_circle(self, circle: Circle):
        area = math.pi * circle.radius ** 2
        print(f"  [Площадь] Площадь круга (R={circle.radius}): {area:.2f}")

    def visit_square(self, square: Square):
        area = square.side ** 2
        print(f"  [Площадь] Площадь квадрата (a={square.side}): {area:.2f}")


class PerimeterCalculator(ShapeVisitor):
    """Посетитель №2: Считает периметр фигур"""
    
    def visit_circle(self, circle: Circle):
        perimeter = 2 * math.pi * circle.radius
        print(f"  [Периметр] Длина окружности (R={circle.radius}): {perimeter:.2f}")

    def visit_square(self, square: Square):
        perimeter = 4 * square.side
        print(f"  [Периметр] Периметр квадрата (a={square.side}): {perimeter:.2f}")


class JsonExporter(ShapeVisitor):
    """Посетитель №3: Экспортирует фигуры в JSON-формат"""
    
    def visit_circle(self, circle: Circle):
        print(f'  [JSON] {{"type": "circle", "radius": {circle.radius}}}')

    def visit_square(self, square: Square):
        print(f'  [JSON] {{"type": "square", "side": {square.side}}}')

if __name__ == "__main__":
    # Создаем список фигур (структура объектов)
    shapes = [
        Circle(5),
        Square(4),
        Circle(2.5)
    ]

    # Создаем посетителей
    area_visitor = AreaCalculator()
    perimeter_visitor = PerimeterCalculator()
    json_visitor = JsonExporter()

    print("--- 1. Считаем площадь всех фигур ---")
    for shape in shapes:
        shape.accept(area_visitor)

    print("\n--- 2. Считаем периметр всех фигур ---")
    for shape in shapes:
        shape.accept(perimeter_visitor)

    print("\n--- 3. Экспортируем все фигуры в JSON ---")
    for shape in shapes:
        shape.accept(json_visitor)