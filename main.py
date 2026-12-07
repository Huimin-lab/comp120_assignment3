import tkinter as tk
from game import Game

if __name__ == '__main__':
    window = tk.Tk()
    game = Game(window)
    window.mainloop()
