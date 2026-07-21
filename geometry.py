from __future__ import annotations


def nearest_point(x: float, y: float, points: list[tuple[float, float]]) -> tuple[float, float] | None:
    # Pure geometry, no entity knowledge: given a point and a list of candidate
    # points, return whichever candidate is closest. Returns None if `points`
    # is empty, so callers know to fall back to their own default behavior
    # (e.g. Shark wandering when there's nothing left to chase).
    #
    # Used by Shark to chase (targets.positions or minnows.positions) and by
    # Minnows to flee (shark position) -- "toward" vs "away" is the caller's
    # decision (chase = steer at the result, flee = steer at result + pi),
    # not this function's.
    #
    # Compare squared distances instead of true distance (math.hypot/sqrt) --
    # only the ordering matters for picking the closest one, not the actual
    # magnitude, so skip the sqrt call for every candidate.
    #
    # best = None
    # best_dist_sq = infinity
    # for each (px, py) in points:
    #     dist_sq = (px - x)**2 + (py - y)**2
    #     if dist_sq < best_dist_sq: remember it as best
    # return best
    pass


def distance_sq(x1: float, y1: float, x2: float, y2: float) -> float:
    # Squared distance between two points. Used for threshold checks like
    # Targets.check_eaten (is this point within eat_radius?) -- compare
    # against eat_radius**2 instead of calling math.hypot and comparing
    # against eat_radius, to skip the sqrt there too.
    #
    # return (x2 - x1)**2 + (y2 - y1)**2
    pass