import tkinter as tk
import unittest
from game import Game
from game_objects import GameObject


class GameTests(unittest.TestCase):
    def setUp(self):
        self.window = tk.Tk()
        self.game = Game(self.window)
        self.game.start()

    def tearDown(self):
        if self.game.timer is not None:
            self.window.after_cancel(self.game.timer)
        self.window.destroy()

    def test_start_and_restart(self):
        self.assertTrue(self.game.running)
        self.game.player.add_score()
        self.game.start()
        self.assertEqual(self.game.player.get_score(), 0)
        self.assertEqual(self.game.player.get_lives(), 3)

    def test_boundaries(self):
        self.game.move_player(-1000, -1000)
        self.assertEqual(self.game.player.position()[:2], [0, 45])
        self.game.move_player(1000, 1000)
        self.assertEqual(self.game.player.position()[2:], [600, 400])

    def test_coins_and_win(self):
        for _ in range(10):
            self.game.canvas.coords(self.game.coin.item, *self.game.player.position())
            self.game.check_collisions()
        self.assertEqual(self.game.player.get_score(), 10)
        self.assertFalse(self.game.running)

    def test_collision_and_loss(self):
        for _ in range(3):
            self.game.canvas.coords(self.game.obstacles[0].item, *self.game.player.position())
            self.game.check_collisions()
        self.assertEqual(self.game.player.get_lives(), 0)
        self.assertFalse(self.game.running)

    def test_obstacle_bounce(self):
        obstacle = self.game.obstacles[0]
        self.game.canvas.coords(obstacle.item, 568, 100, 600, 132)
        obstacle.speed = 5
        obstacle.move()
        self.assertEqual(obstacle.speed, -5)
        self.assertEqual(obstacle.position()[0], 563)

    def test_abstraction(self):
        with self.assertRaises(TypeError):
            GameObject(self.game.canvas, 0)


if __name__ == '__main__':
    unittest.main()
