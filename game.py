import tkinter as tk
from player import Player
from game_objects import Coin, Obstacle


class Game:
    def __init__(self, window):
        self.window = window
        window.title('Treasure Hunt')
        window.resizable(False, False)
        self.canvas = tk.Canvas(window, width=600, height=400, bg='white', highlightthickness=0)
        self.canvas.pack()
        self.message = tk.Label(window, text='Collect 10 coins. Avoid red blocks. Use arrow keys.')
        self.message.pack(pady=5)
        tk.Button(window, text='Start / Restart', command=self.start).pack(pady=5)
        self.running = False
        self.timer = None
        window.bind('<Left>', lambda event: self.move_player(-20, 0))
        window.bind('<Right>', lambda event: self.move_player(20, 0))
        window.bind('<Up>', lambda event: self.move_player(0, -20))
        window.bind('<Down>', lambda event: self.move_player(0, 20))
        self.canvas.create_text(300, 180, text='TREASURE HUNT', font=('Arial', 30, 'bold'))
        self.canvas.create_text(300, 230, text='Click Start to play')

    def start(self):
        if self.timer is not None:
            self.window.after_cancel(self.timer)
            self.timer = None
        self.canvas.delete('all')
        self.player = Player(self.canvas)
        self.coin = Coin(self.canvas)
        self.obstacles = [Obstacle(self.canvas, 30, 100, 5),
                          Obstacle(self.canvas, 450, 190, -7),
                          Obstacle(self.canvas, 100, 280, 6)]
        self.place_coin()
        self.score_text = self.canvas.create_text(80, 20, font=('Arial', 16))
        self.lives_text = self.canvas.create_text(520, 20, font=('Arial', 16))
        self.canvas.create_line(0, 40, 600, 40, fill='gray')
        self.running = True
        self.message.config(text='Collect 10 coins. Avoid red blocks. Use arrow keys.')
        self.update_display()
        self.window.focus_set()
        self.game_loop()

    def place_coin(self):
        self.coin.move()
        while self.coin.touches(self.player) or any(self.coin.touches(o) for o in self.obstacles):
            self.coin.move()

    def update_display(self):
        self.canvas.itemconfig(self.score_text, text=f'Score: {self.player.get_score()}/10')
        self.canvas.itemconfig(self.lives_text, text=f'Lives: {self.player.get_lives()}')

    def move_player(self, dx, dy):
        if self.running:
            self.player.move(dx, dy)
            self.check_collisions()

    def check_collisions(self):
        if any(self.player.touches(o) for o in self.obstacles):
            self.player.lose_life()
            self.player.reset_position()
            self.message.config(text='Watch out! You lost a life.')
        elif self.player.touches(self.coin):
            self.player.add_score()
            self.place_coin()
            self.message.config(text='Great! You collected a coin.')
        self.update_display()
        if self.player.get_lives() == 0:
            self.finish('GAME OVER')
        elif self.player.get_score() >= 10:
            self.finish('YOU WIN!')

    def game_loop(self):
        self.timer = None
        if not self.running:
            return
        for obstacle in self.obstacles:
            obstacle.move()
        self.check_collisions()
        if self.running:
            self.timer = self.window.after(50, self.game_loop)

    def finish(self, text):
        self.running = False
        if self.timer is not None:
            self.window.after_cancel(self.timer)
            self.timer = None
        self.canvas.create_rectangle(120, 155, 480, 245, fill='white', outline='black')
        self.canvas.create_text(300, 200, text=text, font=('Arial', 30, 'bold'))
        self.message.config(text='Click Start / Restart to play again.')
