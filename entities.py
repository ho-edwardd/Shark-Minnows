from __future__ import annotations

import math
import random
from dataclasses import dataclass, field

from config import WIDTH, HEIGHT


@dataclass
class Shark:
    x: float
    y: float
    heading: float = 0.0
    speed: float = 160.0
    max_turn_rate: float = 2.5
    length: float = 46.0
    color: tuple[int, int, int] = (60, 60, 70)

    wander_heading: float = field(default_factory=lambda: random.uniform(0, 2 * math.pi))
    _wander_timer: float = 0.0

    def choose_target_heading(self, dt: float) -> None:
        self._wander_timer -= dt
        if self._wander_timer <= 0:
            self.wander_heading += random.uniform(-1.2, 1.2)
            self._wander_timer = random.uniform(0.6, 1.8)

    def steer_toward(self, target_heading: float, dt: float) -> None:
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
        if self.x < margin:
            self.x = margin
            bounced = True
        elif self.x > WIDTH - margin:
            self.x = WIDTH - margin
            bounced = True
        if self.y < margin:
            self.y = margin
            bounced = True
        elif self.y > HEIGHT - margin:
            self.y = HEIGHT - margin
            bounced = True

        if bounced:
            self.heading += math.pi
            self.wander_heading = self.heading + random.uniform(-0.5, 0.5)
