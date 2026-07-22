from __future__ import annotations
import math
import numpy as np


def distance_sq(x: float, y: float, x1: float, y1: float) -> float: 
    return (x1-x)**2 + (y1-y)**2

def nearest_point(x: float, y: float, points: list[tuple[float, float]]) -> tuple[float, float] | None:
    # Given a point and a list of candidate points, return whichever candidate is closest.
    # Returns None if `points` is empty, so callers know to fall back to their own default behavior
    closest_target = None
    closest_distance = math.inf
    if not points:
        return None
    else:
        for (x_i,y_i) in points:
            # calculate closest neighbors
            dist = distance_sq(x,y,x_i,y_i)
            if dist < closest_distance:
                closest_distance = dist
                closest_target = (x_i,y_i)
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
    # index of minimum distances squared in array (5,25) -> 0 -> points[index 0] -> (x_0,y_0)
    closest_target = points[dist_sq.argmin()]
    return closest_target