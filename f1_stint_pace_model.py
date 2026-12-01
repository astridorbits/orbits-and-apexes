#!/usr/bin/env python3
"""
Formula 1 Tyre Degradation & Undercut Strategy Estimator (Pure Python)
Author: Astrid Bergström (@astridorbits) — https://astridbergstrom.com
"""

COMPOUNDS = {
    "soft":   {"offset_s": 0.00, "deg_per_lap_s": 0.14, "cliff_lap": 16, "cliff_penalty_s": 0.45},
    "medium": {"offset_s": 0.55, "deg_per_lap_s": 0.08, "cliff_lap": 28, "cliff_penalty_s": 0.30},
    "hard":   {"offset_s": 1.05, "deg_per_lap_s": 0.04, "cliff_lap": 42, "cliff_penalty_s": 0.20},
}


def simulate_stint(compound: str, laps: int, base_lap_s: float = 82.5, fuel_effect_s: float = 0.055) -> list[float]:
    spec = COMPOUNDS[compound]
    times = []
    for lap in range(1, laps + 1):
        wear = spec["deg_per_lap_s"] * (lap - 1)
        cliff = spec["cliff_penalty_s"] * max(0, lap - spec["cliff_lap"])
        fuel_gain = -fuel_effect_s * (lap - 1)
        times.append(round(base_lap_s + spec["offset_s"] + wear + cliff + fuel_gain, 3))
    return times


def compare_strategies(total_laps: int = 57, pit_loss_s: float = 21.5) -> None:
    one_stop = sum(simulate_stint("medium", 25)) + pit_loss_s + sum(simulate_stint("hard", total_laps - 25))
    two_stop = (
        sum(simulate_stint("soft", 15))
        + pit_loss_s
        + sum(simulate_stint("medium", 22))
        + pit_loss_s
        + sum(simulate_stint("medium", total_laps - 37))
    )
    print(f"Race distance: {total_laps} laps | Pit loss: {pit_loss_s}s")
    print(f"  1-Stop (Medium -> Hard):        {one_stop:.2f}s")
    print(f"  2-Stop (Soft -> Med -> Med):    {two_stop:.2f}s")
    winner = "1-Stop" if one_stop < two_stop else "2-Stop"
    print(f"  Faster strategy: {winner} by {abs(one_stop - two_stop):.2f}s")


if __name__ == "__main__":
    compare_strategies()
