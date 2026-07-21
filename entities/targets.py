from __future__ import annotations
from dataclasses import dataclass, field
from config import WIDTH, HEIGHT
from geometry import distance_sq
import random


@dataclass
class Targets:
    # Static list of (x, y) points currently on the map. Order doesn't matter,
    # so removing an eaten target with a swap-and-pop 
    positions: list[tuple[float, float]] = field(default_factory=list)
    # Visual size, used for drawing and for eat-distance math
    radius: float = 6.0
    color: tuple[int, int, int] = (0, 180, 0)


    def spawn(self, count: int, margin: float) -> None:
        self.positions = []
        # Populate `positions` with `count` random points.
        # Has to be within margin, WIDTH - margin, and HEIGHT - margin
        for _ in range(count):
            x = random.uniform(margin, WIDTH - margin)
            y = random.uniform(margin, HEIGHT - margin)
            self.positions.append((x, y))


    def check_eaten(self, x: float, y: float, eat_distance: float) -> int:
        # Called once per frame with the shark's position. Any target within
        # `eat_distance` (e.g. shark.length/2 + self.radius) counts as eaten:
        # remove it from self.positions.
        #
        # Return the number eaten this frame so game.py can track a score.
        #
        # eat_distance_sq = eat_distance ** 2
        # survivors = []
        # eaten_count = 0
        # for each (tx, ty) in self.positions:
        #     if distance_sq(x, y, tx, ty) <= eat_distance_sq:
        #         eaten_count += 1
        #     else:
        #         survivors.append((tx, ty))
        # self.positions = survivors
        # return eaten_count
        pass