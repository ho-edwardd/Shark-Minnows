from __future__ import annotations
from dataclasses import dataclass, field
from config import WIDTH, HEIGHT


@dataclass
class Targets:
    # Static list of (x, y) points currently on the map. Order doesn't matter,
    # so removing an eaten target with a swap-and-pop (or list comprehension)
    # is fine -- no need to preserve position order.
    positions: list[tuple[float, float]] = field(default_factory=list)

    # Visual size, used for drawing and for eat-distance math
    radius: float = 6.0

    color: tuple[int, int, int] = (0, 180, 0)


    def spawn(self, count: int) -> None:
        # Populate `positions` with `count` random points.
        # Reuse the same margin idea as Shark._bounce_off_walls so targets
        # don't spawn flush against the edge (e.g. margin = self.radius * 2).
        # for _ in range(count):
        #     x = random.uniform(margin, WIDTH - margin)
        #     y = random.uniform(margin, HEIGHT - margin)
        #     append (x, y) to self.positions
        pass


    def nearest_to(self, x: float, y: float) -> tuple[float, float] | None:
        # Given the shark's current position, find which target it should
        # steer toward. Return None if self.positions is empty (no targets left)
        # so the caller knows to fall back to wander behavior.
        #
        # Compare squared distances (dx*dx + dy*dy) instead of math.hypot/sqrt --
        # you only need to know which is smallest, not the actual distance,
        # so skip the sqrt call for every candidate.
        #
        # best = None
        # best_dist_sq = infinity
        # for each (tx, ty) in self.positions:
        #     dist_sq = (tx - x)**2 + (ty - y)**2
        #     if dist_sq < best_dist_sq: remember it
        # return best
        pass


    def check_eaten(self, x: float, y: float, eat_distance: float) -> int:
        # Called once per frame with the shark's position. Any target within
        # `eat_distance` (e.g. shark.length/2 + self.radius) counts as eaten:
        # remove it from self.positions.
        #
        # Return the number eaten this frame so game.py can track a score.
        #
        # survivors = []
        # eaten_count = 0
        # for each (tx, ty) in self.positions:
        #     if distance((tx, ty), (x, y)) <= eat_distance:
        #         eaten_count += 1
        #     else:
        #         survivors.append((tx, ty))
        # self.positions = survivors
        # return eaten_count
        pass