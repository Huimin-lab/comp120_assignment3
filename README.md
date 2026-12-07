# Treasure Hunt

COMP120 Assignment 3

## Group members and repository
- [Huimin He, Yufan Ye, Nathan.cruzmontejo]
- GitHub URL: https://github.com/Huimin-lab/comp120_assignment3

## Game description and objective
Treasure Hunt is a graphical game where the player collects gold coins and avoids moving red obstacles. The goal is to collect 10 coins before losing all three lives.

## Rules and controls
- Click Start / Restart to begin or reset the game.
- Use the four arrow keys to move the blue player.
- Collect a gold coin to gain one point. A new coin appears at a random location.
- Touching a red obstacle removes one life and returns the player to the starting position.
- The player wins at 10 points and loses when lives reach zero.
- The score, lives and feedback are displayed on the screen.

## How to run
Install Python 3 with Tkinter. Open the project folder in VS Code and run `python main.py` (or `python3 main.py` on macOS). No third-party packages or image files are required.

## Main classes
- Game: creates the interface, handles controls, checks collisions and manages the game loop.
- GameObject: abstract parent class that provides position and collision methods.
- Player: controls movement, score and lives.
- Coin: moves to a random location when collected.
- Obstacle: moves horizontally and changes direction at the edges.

## Four OOP principles
1. Encapsulation: Player keeps `__score` and `__lives` private. Methods such as `add_score()`, `lose_life()` and the getters control access.
2. Inheritance: Player, Coin and Obstacle inherit from GameObject and reuse its position() and touches() methods.
3. Polymorphism: Each subclass implements move() differently. Player moves based on arrow keys, Coin changes to a random position, and Obstacle moves horizontally.
4. Abstraction: GameObject inherits from ABC and uses @abstractmethod for move(). Each concrete subclass must implement move().

## Python libraries
- tkinter: graphical interface and keyboard events.
- random: random coin positions.
- abc: abstract class and method.
- unittest: automated testing.

## Testing
Run `python -m unittest -v test_game` in a graphical desktop environment. Six automated tests passed during draft development: start/restart, movement boundaries, coin scoring and winning, collision and losing, obstacle bounce, and abstract class enforcement. The group must also manually test keyboard controls and visual appearance on its own computer before submission.

## Group contributions
Complete this section with actual work performed by each member. Do not claim work that was not performed.
- Huimin: Worked on the game interface, game loop, and GitHub repository management.
- Yeyufan:Worked on player movement, scoring, and the lives system.


Classroom reference: Catch the Falling Object, Dr. Ayesha Manzer. This draft uses the same Tkinter concepts with a different game design. Review and adapt the draft as a group before submission.
