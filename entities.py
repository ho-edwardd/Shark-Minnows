from __future__ import annotations
import math
import random
from dataclasses import dataclass, field
from config import WIDTH, HEIGHT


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
    # Direction/angle the entity is heading towards/trying to face
    wander_heading: float = field(default_factory=lambda: random.uniform(0, 2 * math.pi))
    # Duration of time to go towards wandering direction/angle before changing directions
    _wander_timer: float = 0.0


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
        max_delta = self.max_turn_rate * dt
        self.heading += max(-max_delta, min(max_delta, diff))

    def update(self, dt: float) -> None:
        self.choose_target_heading(dt)
        self.steer_toward(self.wander_heading, dt)
        self.x += math.cos(self.heading) * self.speed * dt
        self.y += math.sin(self.heading) * self.speed * dt
        self._bounce_off_walls()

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


#         PyGames Coordinates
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


#@dataclass
#class Targets: