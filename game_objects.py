from abc import ABC, abstractmethod
import random


# Abstraction: all game objects must implement move().
class GameObject(ABC):
    def __init__(self, canvas, item):
        self.canvas = canvas
        self.item = item

    def position(self):
        return self.canvas.coords(self.item)

    def touches(self, other):
        a = self.position()
        b = other.position()
        return a[0] < b[2] and a[2] > b[0] and a[1] < b[3] and a[3] > b[1]

    @abstractmethod
    def move(self, dx=0, dy=0):
        pass


class Coin(GameObject):
    def __init__(self, canvas):
        super().__init__(canvas, canvas.create_oval(0, 0, 24, 24, fill='gold'))

    def move(self, dx=0, dy=0):
        x = random.randint(0, 576)
        y = random.randint(45, 376)
        self.canvas.coords(self.item, x, y, x + 24, y + 24)


class Obstacle(GameObject):
    def __init__(self, canvas, x, y, speed):
        super().__init__(canvas, canvas.create_rectangle(x, y, x + 32, y + 32, fill='red'))
        self.speed = speed

    def move(self, dx=0, dy=0):
        x1, y1, x2, y2 = self.position()
        if x1 + self.speed < 0 or x2 + self.speed > 600:
            self.speed = -self.speed
        self.canvas.move(self.item, self.speed, 0)
