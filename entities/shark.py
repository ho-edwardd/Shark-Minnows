from __future__ import annotations
import math
import random
from dataclasses import dataclass, field
from config import WIDTH, HEIGHT
from geometry import nearest_point
from .targets import Targets


@dataclass
class Shark:
    x: float
    y: float
    length: float = 46.0
    color: tuple[int, int, int] = (102, 51, 153)
    speed: float = 160.0
    # Rate at which shark will turn from heading to wandering_heading goal
    max_turn_rate: float = 2.5
    # Direction/angle entity is facing
    heading: float = 0.0
    # Set direction/angle the entity will be heading towards/trying to face
    # Make it so each shark doesnt start the same way as well
    wander_heading: float = field(default_factory=lambda: random.uniform(0, 2 * math.pi))
    # Duration of time to go towards wandering direction/angle before changing directions
    _wander_timer: float = 0.0
    # # How close (distance between shark center and target center) counts as "eaten".
    # eat_radius: float = 25.0

    # fall back when nothing to eat
    def choose_target_heading(self, dt: float) -> None:
        # dt is a non-negative float to represent time remaining
        # if _wander_timer minus frames per update is less than 0,
        self._wander_timer -= dt
        if self._wander_timer <= 0:
            # assign new direction to wander, since we aren't always going straight
            self.wander_heading += random.uniform(-1.2, 1.2)
            # assign a new timer to begin which we subtract dt again,
            # until _wander_timer reaches 0 again; i.e., restarting the clock
            self._wander_timer = random.uniform(0.6, 1.8)

    def steer_toward(self, target_heading: float, dt: float) -> None:
        # calculate the difference between where the shark is currently facing (heading)
        # vs. 
        # the direction its trying to head towards (wander_heading)
        # Firstly, take the difference to get the angle needed to turn
        # FIX: Added (diff + π) % 2π - π
        # If heading = 0.1 and target_heading = 6.2, this prevents shark from turning 6.1 radians
        # and doing a full rotation left when it only needs to head -0.18 radians right.
        diff = (target_heading - self.heading + math.pi) % (2 * math.pi) - math.pi
        # maximum angle allowed to rotate per frame for smooth traveling
        max_delta = self.max_turn_rate * dt
        # change direction of the shark by no more than smallest avaliable diff
        # add -max_delta for safe guard against very large negative diffs
        # i.e., max_delta = 0.05, but diff = -3.2, dont want shark to snap 
        # -3.2 radians, so instead snap -0.05 radians
        self.heading += max(-max_delta, min(max_delta, diff))


    def seek_target_heading(self, targets: Targets) -> float | None:
        # PSEUDOCODE -- ask geometry directly for the closest target point;
        # Targets no longer has a nearest_to method to call.
        # nearest = nearest_point(self.x, self.y, targets.positions)
        # if nearest is None:
        #     return None   # nothing left to chase
        # tx, ty = nearest
        # return math.atan2(ty - self.y, tx - self.x)
        pass

    # PSEUDOCODE -- signature changes from (self, dt) to (self, dt, targets=None):
    # def update(self, dt: float, targets: Targets | None = None) -> None:
    def update(self, dt: float) -> None:
        # PSEUDOCODE -- replace the choose_target_heading()/steer_toward() pair
        # below with:
        # target_heading = self.seek_target_heading(targets) if targets else None
        # if target_heading is None:
        #     self.choose_target_heading(dt)
        #     target_heading = self.wander_heading
        # decide whether to nudge target direction angle this frame to a new target direction based on frames
        self.choose_target_heading(dt)
        # calculate allowed angle distance to turn towards target and set the sharks current facing position to new value
        # PSEUDOCODE -- steer_toward(target_heading, dt) instead of self.wander_heading:
        self.steer_toward(self.wander_heading, dt)
        # turn the shark in that direction, travel in that new angle direction for self.speed for this frames elapsed time dt
        self.x += math.cos(self.heading) * self.speed * dt
        self.y += math.sin(self.heading) * self.speed * dt
        # check if you passed inner square wall boundary (i.e., touched wall)
        self._bounce_off_walls()
        # PSEUDOCODE -- new, after the bounce check: eat anything now in range.
        # if targets:
        #     targets.check_eaten(self.x, self.y, self.eat_radius)

    def _bounce_off_walls(self) -> None:
        margin = self.length
        bounced = False
        # if center point is within one body length of the map edges, treat it as touched
        if self.x < margin:   
            # signal edge has been touched
            bounced = True
        elif self.x > WIDTH - margin:
            bounced = True 
        if self.y < margin:
            bounced = True 
        elif self.y > HEIGHT - margin:
            bounced = True
            
        # when edged touched
        if bounced:
            # flip the shark's swim direction 180 degrees
            self.heading += math.pi
            # Add left/right variance so it's not a perfect 180 after contact.
            # random.uniform(-0.5, 0.5) produces a float used  in radians (~±28.6°);
            # roughly half the time the shark turns left, half the time right,
            # relative to the direction it's now facing.
            self.wander_heading = self.heading + random.uniform(-0.5, 0.5)



#         PyGames Coordinates (Wall's Diagram)
# In PyGames, the y-axis increase downwards. The x-axis increase normally rightwards.
# 
# Turning Rules Explained:
#
# If at any time the shark center point is within this margin of space above the boundaries
# of the map, whether the x or y axis, then that means an edge has been reached and it bounce.
# Essentially draws inner square that defines allowable movement range before turning once
# it enters area between outer square edge and inner square edge.
#              Top
#      y-axis    
#        0 -------------
#        1 - --------- -
#  Left  2 - -       - -   Right
#        3 - -       - -
#        4 - --------- -
#        5 -------------  
#          0 1 2 3 4 5 6  x-axis
#               Bottom
