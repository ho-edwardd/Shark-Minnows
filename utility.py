from __future__ import annotations
import math
import numpy as np


def nearest_point(x: float, y: float, points: list[tuple[float, float]]) -> tuple[float, float] | None:
    # Given a point and a list of candidate points, return whichever candidate is closest.
    # Returns None if `points` is empty, so callers know to fall back to their own default behavior
    closest_target = None
    closest_distance = math.inf
    if not points:
        return None
    else:
        # get the index alongside each point with enumerate
        for i, (x_i,y_i) in enumerate(points):
            # calculate closest neighbors
            dist = (x_i-x)**2 + (y_i-y)**2
            if dist < closest_distance:
                closest_distance = dist
                closest_target = points[i]
    return closest_target
    
def nearest_point_eff(x: float, y: float, points: list[tuple[float, float]]) -> tuple[float, float] | None:
    # Getting distance using numpy arrays for efficiency instead
    closest_target = None
    if not points:
        return None
    arr = np.asarray(points)
    # ([1,2] - [0,0], [3,4] - [0,0])
    diff_arr = (arr - np.array([x,y]))
    # ([(1-0)^2],(2-0)^2], [(3-0)^2,(4-0)^2])
    # (1 + 4, 9 + 16) -> (5,25)
    dist_sq = (diff_arr**2).sum(axis=1)
    # min(5,25) -> 25 -> points[index 25] -> (x_25,y_25)
    closest_target = points[dist_sq.argmin()]
    return closest_target