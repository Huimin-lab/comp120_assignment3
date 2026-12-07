from game_objects import GameObject


class Player(GameObject):
    def __init__(self, canvas):
        super().__init__(canvas, canvas.create_rectangle(280, 350, 312, 382, fill='royalblue'))
        # Encapsulation: score and lives are private attributes.
        self.__score = 0
        self.__lives = 3

    def get_score(self):
        return self.__score

    def get_lives(self):
        return self.__lives

    def add_score(self):
        self.__score += 1

    def lose_life(self):
        self.__lives = max(0, self.__lives - 1)

    def reset_position(self):
        self.canvas.coords(self.item, 280, 350, 312, 382)

    def move(self, dx=0, dy=0):
        x1, y1, x2, y2 = self.position()
        dx = max(-x1, min(dx, 600 - x2))
        dy = max(45 - y1, min(dy, 400 - y2))
        self.canvas.move(self.item, dx, dy)
