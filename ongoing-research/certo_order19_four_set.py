"""Crossing capacity if no neighborhood sees a reservable four-set base."""
from certo import LPSpec


def spec():
    return LPSpec(
        title="Order 19: four-set cut and eight single-vertex switches",
        var_names=["t", "z"],
        bounds={"t": (0, 32), "z": (0, 40)},
        obj={"t": 1, "z": 1},
        cons=[
            ("minimum_degree", {"t": 1}, ">=", 12),
            ("switch_sum", {"t": 6}, "<=", 80),
            ("one_exception", {"z": 1}, "<=", 8),
        ],
    )
