"""Synthetic temporal mask audit; no real imagery or contest materials."""
import json
import math


def audit(before, after, valid, cell_area_m2):
    """Compare already aligned binary grids; unknown/excluded cells are not changes."""
    if isinstance(cell_area_m2, bool) or not isinstance(cell_area_m2, (int, float)) or not math.isfinite(cell_area_m2) or cell_area_m2 <= 0:
        raise ValueError("cell_area_m2 must be positive and finite")
    if not before or not before[0]:
        raise ValueError("empty grid")
    h, w = len(before), len(before[0])
    for grid in (before, after, valid):
        if len(grid) != h or any(len(row) != w for row in grid):
            raise ValueError("grid shape mismatch")
    counts = dict(stable_background=0, stable_foreground=0, gained=0, lost=0, excluded=0, unknown=0)
    for r in range(h):
        for c in range(w):
            a, b, v = before[r][c], after[r][c], valid[r][c]
            if any(x is not None and type(x) is not int for x in (a, b)) or a not in (0, 1, None) or b not in (0, 1, None) or type(v) is not bool:
                raise ValueError("expected binary integer masks, None for unknown, and boolean validity")
            if not v:
                key = "excluded"
            elif a is None or b is None:
                key = "unknown"
            else:
                key = {(0, 0): "stable_background", (1, 1): "stable_foreground", (0, 1): "gained", (1, 0): "lost"}[a, b]
            counts[key] += 1
    comparable = h * w - counts["excluded"] - counts["unknown"]
    return {"counts": counts, "comparable_cells": comparable,
            "gained_m2": counts["gained"] * cell_area_m2 if comparable else None,
            "lost_m2": counts["lost"] * cell_area_m2 if comparable else None,
            "net_m2": (counts["gained"] - counts["lost"]) * cell_area_m2 if comparable else None,
            "coverage_fraction": comparable / (h * w)}


def demo():
    return audit([[0, 1, 1], [0, 1, None]], [[1, 1, 0], [0, 0, 1]],
                 [[True, True, True], [True, False, True]], 4)


if __name__ == "__main__":
    print(json.dumps(demo(), indent=2))
