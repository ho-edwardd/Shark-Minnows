from __future__ import annotations
import math
import pygame
from entities import Shark


def draw_shark(surface: pygame.Surface, shark: Shark) -> None:
    half_len = shark.length / 1.5
    head_width = shark.length * 0.25
    tail_width = head_width * 0.45
    nose_radius = head_width * 1.15
    nose_segments = 10

    forward = (math.cos(shark.heading), math.sin(shark.heading))
    left = (math.cos(shark.heading + math.pi / 2), math.sin(shark.heading + math.pi / 2))

    def point(forward_offset: float, side_offset: float) -> tuple[float, float]:
        return (
            shark.x + forward[0] * forward_offset + left[0] * side_offset,
            shark.y + forward[1] * forward_offset + left[1] * side_offset,
        )

    nose_center = point(half_len - nose_radius, 0)
    nose_arc = []
    for i in range(nose_segments + 1):
        t = -math.pi / 2 + math.pi * i / nose_segments
        nose_arc.append((
            nose_center[0] + math.cos(t) * nose_radius * forward[0] + math.sin(t) * nose_radius * left[0],
            nose_center[1] + math.cos(t) * nose_radius * forward[1] + math.sin(t) * nose_radius * left[1],
        ))

    tail_left = point(-half_len, tail_width)
    tail_right = point(-half_len, -tail_width)
    pygame.draw.polygon(surface, shark.color, nose_arc + [tail_left, tail_right])

    # Pectoral fins: swept-back triangles attached near the front third of the body.
    pectoral_forward = half_len * 0.25
    pectoral_span = half_len * 0.5
    pectoral_reach = head_width * 2.9
    for side in (1, -1):
        base_front = point(pectoral_forward, side * head_width * 0.9)
        base_back = point(pectoral_forward - pectoral_span, side * head_width * 0.9)
        tip = point(pectoral_forward - pectoral_span * 0.6, side * (head_width * 0.9 + pectoral_reach))
        pygame.draw.polygon(surface, shark.color, [base_front, tip, base_back])

    # Dorsal fin: forward-swept triangle centered on the spine, drawn a shade darker
    # so it reads as a raised fin rather than blending into the body outline.
    dorsal_color = tuple(max(0, c - 25) for c in shark.color)
    dorsal_tip = point(half_len * 0.25, 0)
    dorsal_left = point(-half_len * 0.2, head_width * 0.85)
    dorsal_right = point(-half_len * 0.2, -head_width * 0.85)
    pygame.draw.polygon(surface, dorsal_color, [dorsal_tip, dorsal_left, dorsal_right])

    # Forked tail: two lobes flare out wide from the thin tail stalk, swept out from a
    # shared notch behind the body.
    fork_notch = point(-(half_len + 6), 0)
    tail_reach = half_len * 0.85
    tail_span = head_width * 2.3
    fin_tip_upper = point(-(half_len + tail_reach), tail_span)
    fin_tip_lower = point(-(half_len + tail_reach), -tail_span)
    pygame.draw.polygon(surface, shark.color, [tail_left, fin_tip_upper, fork_notch])
    pygame.draw.polygon(surface, shark.color, [tail_right, fin_tip_lower, fork_notch])
