#!/usr/bin/env python3
"""
CraftLab Knitting Gauge & Yarn Calculator
Work out stitches/rows from a swatch and estimate yarn for a panel.
Author: Shabd Vyas
"""
from dataclasses import dataclass
import math


@dataclass
class Gauge:
    stitches_per_10cm: float
    rows_per_10cm: float

    def __post_init__(self):
        if self.stitches_per_10cm <= 0 or self.rows_per_10cm <= 0:
            raise ValueError("Gauge values must be positive")

    @property
    def stitches_per_cm(self):
        return self.stitches_per_10cm / 10.0

    @property
    def rows_per_cm(self):
        return self.rows_per_10cm / 10.0


@dataclass
class YarnBall:
    name: str
    metres: float
    grams: float
    price_inr: float


def stitches_for_width(gauge, width_cm, edge_stitches=2):
    """Stitches to cast on, including edge/selvedge stitches."""
    if width_cm <= 0:
        raise ValueError("width_cm must be positive")
    return math.ceil(gauge.stitches_per_cm * width_cm) + edge_stitches


def rows_for_length(gauge, length_cm):
    if length_cm <= 0:
        raise ValueError("length_cm must be positive")
    return math.ceil(gauge.rows_per_cm * length_cm)


def finished_size(gauge, stitches, rows):
    return stitches / gauge.stitches_per_cm, rows / gauge.rows_per_cm


def estimate_yarn_metres(gauge, width_cm, length_cm, metres_per_stitch=0.018):
    """Rough yarn use: every stitch consumes a small length of yarn."""
    total_stitches = stitches_for_width(gauge, width_cm) * rows_for_length(gauge, length_cm)
    return total_stitches, total_stitches * metres_per_stitch


def balls_needed(metres_needed, ball, safety_margin=0.10):
    """Always buy a margin; dye lots differ between purchases."""
    with_margin = metres_needed * (1 + safety_margin)
    return math.ceil(with_margin / ball.metres), with_margin


def gauge_difference(pattern_gauge, your_gauge):
    """Percent difference; >5% usually means change needle size."""
    return (your_gauge.stitches_per_10cm - pattern_gauge.stitches_per_10cm) \
        / pattern_gauge.stitches_per_10cm * 100


def needle_advice(diff_percent):
    if abs(diff_percent) <= 5:
        return "Gauge is close enough - cast on!"
    if diff_percent > 5:
        return "Too many stitches: try a larger needle."
    return "Too few stitches: try a smaller needle."


def ribbing_stitches(stitches, repeat=4):
    """Round stitch count to a ribbing repeat (e.g. k2p2 = 4)."""
    return int(round(stitches / repeat) * repeat)


def demo():
    gauge = Gauge(stitches_per_10cm=22, rows_per_10cm=30)
    pattern = Gauge(stitches_per_10cm=20, rows_per_10cm=28)
    ball = YarnBall("DK Cotton", metres=120, grams=50, price_inr=149)
    width, length = 50, 60  # sweater front panel, cm
    sts = stitches_for_width(gauge, width)
    rows = rows_for_length(gauge, length)
    total, metres = estimate_yarn_metres(gauge, width, length)
    balls, with_margin = balls_needed(metres, ball)
    print("=== CraftLab Knitting Gauge & Yarn Calculator ===")
    print(f"Gauge: {gauge.stitches_per_10cm} sts x {gauge.rows_per_10cm} rows / 10 cm")
    print(f"Panel: {width} x {length} cm -> cast on {sts} sts, work {rows} rows")
    print(f"Ribbing-friendly cast-on (k2p2): {ribbing_stitches(sts)} sts")
    print(f"Total stitches: {total:,}")
    print(f"Yarn estimate: {metres:.1f} m ({with_margin:.1f} m with 10% margin)")
    print(f"Balls of {ball.name} ({ball.metres} m): {balls} "
          f"= {balls * ball.grams:.0f} g, Rs {balls * ball.price_inr:.0f}")
    diff = gauge_difference(pattern, gauge)
    print(f"Vs pattern gauge: {diff:+.1f}% stitches. {needle_advice(diff)}")
    w, l = finished_size(gauge, sts, rows)
    print(f"Check finished size: {w:.1f} x {l:.1f} cm")


if __name__ == "__main__":
    demo()
