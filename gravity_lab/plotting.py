"""PNG plot generation for GravityCouplingLab experiments.

The renderer uses Pillow so the project can generate graphs in lightweight
Python environments that do not include Matplotlib.
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd
import numpy as np
from PIL import Image, ImageDraw, ImageFont


WIDTH = 1000
HEIGHT = 650
MARGIN_LEFT = 120
MARGIN_RIGHT = 40
MARGIN_TOP = 70
MARGIN_BOTTOM = 100
COLORS = ["#1f77b4", "#d62728", "#2ca02c", "#9467bd", "#ff7f0e"]


def _font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    try:
        return ImageFont.truetype("arial.ttf", size=size)
    except OSError:
        return ImageFont.load_default()


def _prepare_path(path: str | Path) -> Path:
    output_path = Path(path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    return output_path


def _scale(value: float, src_min: float, src_max: float, dst_min: float, dst_max: float) -> float:
    if src_max == src_min:
        return (dst_min + dst_max) / 2
    return dst_min + (value - src_min) * (dst_max - dst_min) / (src_max - src_min)


def _nice_bounds(values: list[float], log_y: bool = False) -> tuple[float, float]:
    clean = [v for v in values if pd.notna(v)]
    if log_y:
        clean = [v for v in clean if v > 0]
    if not clean:
        return 0.0, 1.0
    low = min(clean)
    high = max(clean)
    if low == high:
        padding = abs(low) * 0.1 if low else 1.0
        return low - padding, high + padding
    padding = (high - low) * 0.08
    return low - padding, high + padding


def _draw_axes(
    draw: ImageDraw.ImageDraw,
    title: str,
    x_label: str,
    y_label: str,
    y_min: float,
    y_max: float,
    log_x: bool = False,
) -> None:
    axis_font = _font(18)
    title_font = _font(24)
    tick_font = _font(15)
    left = MARGIN_LEFT
    right = WIDTH - MARGIN_RIGHT
    top = MARGIN_TOP
    bottom = HEIGHT - MARGIN_BOTTOM

    draw.text((WIDTH / 2, 25), title, fill="#111111", anchor="mm", font=title_font)
    draw.line((left, top, left, bottom), fill="#222222", width=2)
    draw.line((left, bottom, right, bottom), fill="#222222", width=2)

    for i in range(6):
        frac = i / 5
        y = bottom - frac * (bottom - top)
        value = y_min + frac * (y_max - y_min)
        draw.line((left - 6, y, right, y), fill="#d8d8d8", width=1)
        label = f"{value:.1e}" if abs(value) < 0.01 or abs(value) > 100 else f"{value:.2f}"
        draw.text((left - 12, y), label, fill="#333333", anchor="rm", font=tick_font)

    draw.text(((left + right) / 2, HEIGHT - 38), x_label, fill="#111111", anchor="mm", font=axis_font)
    draw.text((28, (top + bottom) / 2), y_label, fill="#111111", anchor="mm", font=axis_font)
    if log_x:
        draw.text((right, HEIGHT - 70), "log scale", fill="#555555", anchor="rm", font=tick_font)


def _line_chart(
    series: list[tuple[str, list[float], list[float], str]],
    output_path: str | Path,
    title: str,
    x_label: str,
    y_label: str,
    y_min: float | None = None,
    y_max: float | None = None,
    log_x: bool = False,
    log_y: bool = False,
) -> None:
    path = _prepare_path(output_path)
    image = Image.new("RGB", (WIDTH, HEIGHT), "white")
    draw = ImageDraw.Draw(image)
    tick_font = _font(15)

    all_x = [x for _, xs, _, _ in series for x in xs if pd.notna(x)]
    all_y = [y for _, _, ys, _ in series for y in ys if pd.notna(y)]
    if log_x:
        all_x = [x for x in all_x if x > 0]
    if log_y:
        all_y = [y for y in all_y if y > 0]

    x_values = [float(x) for x in all_x]
    y_values = [float(y) for y in all_y]
    if log_x:
        x_values = [float(np.log10(x)) for x in x_values]
    if log_y:
        y_values = [float(np.log10(y)) for y in y_values]

    x_min, x_max = _nice_bounds(x_values)
    derived_y_min, derived_y_max = _nice_bounds(y_values)
    plot_y_min = derived_y_min if y_min is None else y_min
    plot_y_max = derived_y_max if y_max is None else y_max
    if log_y and y_min is not None:
        plot_y_min = float(np.log10(y_min))
    if log_y and y_max is not None:
        plot_y_max = float(np.log10(y_max))

    _draw_axes(draw, title, x_label, y_label, plot_y_min, plot_y_max, log_x=log_x)

    left = MARGIN_LEFT
    right = WIDTH - MARGIN_RIGHT
    top = MARGIN_TOP
    bottom = HEIGHT - MARGIN_BOTTOM

    for label, xs, ys, color in series:
        points = []
        for x, y in zip(xs, ys):
            if pd.isna(x) or pd.isna(y):
                continue
            x_val = float(x)
            y_val = float(y)
            if log_x:
                if x_val <= 0:
                    continue
                x_val = float(np.log10(x_val))
            if log_y:
                if y_val <= 0:
                    continue
                y_val = float(np.log10(y_val))
            px = _scale(x_val, x_min, x_max, left, right)
            py = _scale(y_val, plot_y_min, plot_y_max, bottom, top)
            points.append((px, py))
        if len(points) >= 2:
            draw.line(points, fill=color, width=3)
        for px, py in points:
            draw.ellipse((px - 5, py - 5, px + 5, py + 5), fill=color)

    if len(series) > 1:
        legend_x = WIDTH - 220
        legend_y = 88
        for i, (label, _, _, color) in enumerate(series):
            y = legend_y + i * 28
            draw.line((legend_x, y, legend_x + 28, y), fill=color, width=4)
            draw.text((legend_x + 38, y), label, fill="#222222", anchor="lm", font=tick_font)

    image.save(path)


def plot_force_vs_c(df: pd.DataFrame, output_path: str | Path) -> None:
    ordered = df.sort_values("coupling")
    _line_chart(
        [("force", ordered["coupling"].tolist(), ordered["expected_force"].tolist(), COLORS[0])],
        output_path,
        "Newtonian Force vs Coupling Factor",
        "Coupling factor C",
        "Expected force (N)",
    )


def plot_lines(
    df: pd.DataFrame,
    group_col: str,
    x_col: str,
    y_col: str,
    output_path: str | Path,
    title: str,
    x_label: str,
    y_label: str,
    y_min: float | None = None,
    y_max: float | None = None,
    log_x: bool = False,
    log_y: bool = False,
    skip_groups: set[float | str] | None = None,
) -> None:
    """Plot a grouped line chart from a DataFrame."""
    skip = skip_groups or set()
    series = []
    for index, (group, data) in enumerate(df.groupby(group_col)):
        if group in skip:
            continue
        ordered = data.sort_values(x_col)
        series.append(
            (
                str(group),
                ordered[x_col].tolist(),
                ordered[y_col].tolist(),
                COLORS[index % len(COLORS)],
            )
        )
    _line_chart(
        series,
        output_path,
        title,
        x_label,
        y_label,
        y_min=y_min,
        y_max=y_max,
        log_x=log_x,
        log_y=log_y,
    )


def plot_single_line(
    df: pd.DataFrame,
    x_col: str,
    y_col: str,
    output_path: str | Path,
    title: str,
    x_label: str,
    y_label: str,
    y_min: float | None = None,
    y_max: float | None = None,
    log_x: bool = False,
    log_y: bool = False,
) -> None:
    """Plot a single line chart from a DataFrame."""
    ordered = df.sort_values(x_col)
    _line_chart(
        [("series", ordered[x_col].tolist(), ordered[y_col].tolist(), COLORS[0])],
        output_path,
        title,
        x_label,
        y_label,
        y_min=y_min,
        y_max=y_max,
        log_x=log_x,
        log_y=log_y,
    )


def plot_detectability_vs_c(df: pd.DataFrame, output_path: str | Path) -> None:
    ordered = df.sort_values("coupling")
    _line_chart(
        [
            (
                "detection",
                ordered["coupling"].tolist(),
                ordered["detection_probability"].tolist(),
                COLORS[1],
            )
        ],
        output_path,
        "Monte Carlo Detectability vs Coupling Factor",
        "Coupling factor C",
        "Detection probability",
        y_min=0.0,
        y_max=1.0,
    )


def plot_noise_threshold(df: pd.DataFrame, output_path: str | Path) -> None:
    series = []
    for index, (coupling, group) in enumerate(df.groupby("coupling")):
        if coupling == 1.0:
            continue
        ordered = group.sort_values("noise_std")
        series.append(
            (
                f"C={coupling:g}",
                ordered["noise_std"].tolist(),
                ordered["detection_probability"].tolist(),
                COLORS[index % len(COLORS)],
            )
        )
    _line_chart(
        series,
        output_path,
        "Noise Threshold for Detectability",
        "Noise standard deviation (N)",
        "Detection probability",
        y_min=0.0,
        y_max=1.0,
        log_x=True,
    )


def plot_torsion_angle_shift(df: pd.DataFrame, output_path: str | Path) -> None:
    ordered = df.sort_values("coupling")
    _line_chart(
        [
            (
                "angle shift",
                ordered["coupling"].tolist(),
                ordered["expected_angle_shift_rad"].abs().tolist(),
                COLORS[2],
            )
        ],
        output_path,
        "Torsion Balance Angle Shift vs Coupling Factor",
        "Coupling factor C",
        "Absolute angle shift (rad, log)",
        log_y=True,
    )


def plot_power_curve(df: pd.DataFrame, output_path: str | Path) -> None:
    """Plot analytical power versus trials per condition."""
    series = []
    for index, (coupling, group) in enumerate(df.groupby("coupling")):
        if coupling == 1.0:
            continue
        ordered = group.sort_values("trials_per_condition")
        series.append(
            (
                f"C={coupling:g}",
                ordered["trials_per_condition"].tolist(),
                ordered["power"].tolist(),
                COLORS[index % len(COLORS)],
            )
        )
    _line_chart(
        series,
        output_path,
        "Analytical Power vs Sample Size",
        "Trials per condition",
        "Power",
        y_min=0.0,
        y_max=1.0,
        log_x=True,
    )


def plot_systematics_sensitivity(df: pd.DataFrame, output_path: str | Path) -> None:
    """Plot detection probability versus systematic disturbance scale."""
    series = []
    for index, (coupling, group) in enumerate(df.groupby("coupling")):
        if coupling == 1.0:
            continue
        ordered = group.sort_values("disturbance_scale")
        series.append(
            (
                f"C={coupling:g}",
                ordered["disturbance_scale"].tolist(),
                ordered["detection_probability"].tolist(),
                COLORS[index % len(COLORS)],
            )
        )
    _line_chart(
        series,
        output_path,
        "Detectability Under Systematic Disturbance",
        "Disturbance scale",
        "Detection probability",
        y_min=0.0,
        y_max=1.0,
        log_x=True,
    )


def plot_likelihood_grid(df: pd.DataFrame, output_path: str | Path) -> None:
    """Plot posterior weight over candidate coupling factors."""
    ordered = df.sort_values("coupling")
    _line_chart(
        [
            (
                "posterior",
                ordered["coupling"].tolist(),
                ordered["posterior_weight"].tolist(),
                COLORS[3],
            )
        ],
        output_path,
        "Likelihood Scan for Coupling Factor",
        "Candidate coupling C",
        "Posterior weight",
    )


def plot_geometry_heatmap(df: pd.DataFrame, output_path: str | Path) -> None:
    """Draw a heatmap of SNR over source mass and separation."""
    path = _prepare_path(output_path)
    image = Image.new("RGB", (WIDTH, HEIGHT), "white")
    draw = ImageDraw.Draw(image)
    title_font = _font(24)
    tick_font = _font(15)
    axis_font = _font(18)
    left = MARGIN_LEFT
    right = WIDTH - MARGIN_RIGHT
    top = MARGIN_TOP
    bottom = HEIGHT - MARGIN_BOTTOM

    masses = sorted(df["m1_kg"].unique())
    distances = sorted(df["r_m"].unique())
    values = df.pivot(index="r_m", columns="m1_kg", values="snr").reindex(index=distances, columns=masses)
    max_value = float(values.max().max()) if not values.empty else 1.0
    max_value = max(max_value, 1e-30)

    draw.text((WIDTH / 2, 25), "Geometry Sweep: SNR by Mass and Separation", fill="#111111", anchor="mm", font=title_font)
    cell_w = (right - left) / len(masses)
    cell_h = (bottom - top) / len(distances)
    for y_index, distance in enumerate(distances):
        for x_index, mass in enumerate(masses):
            value = float(values.loc[distance, mass])
            intensity = min(1.0, np.log10(value + 1.0) / np.log10(max_value + 1.0))
            red = int(255 * intensity)
            blue = int(180 * (1.0 - intensity))
            green = int(80 + 120 * intensity)
            x0 = left + x_index * cell_w
            y0 = top + y_index * cell_h
            draw.rectangle((x0, y0, x0 + cell_w, y0 + cell_h), fill=(red, green, blue), outline="#ffffff")
    for x_index, mass in enumerate(masses):
        x = left + (x_index + 0.5) * cell_w
        draw.text((x, bottom + 18), f"{mass:g}", fill="#222222", anchor="mt", font=tick_font)
    for y_index, distance in enumerate(distances):
        y = top + (y_index + 0.5) * cell_h
        draw.text((left - 10, y), f"{distance:g}", fill="#222222", anchor="rm", font=tick_font)
    draw.text(((left + right) / 2, HEIGHT - 38), "Source mass m1 (kg)", fill="#111111", anchor="mm", font=axis_font)
    draw.text((28, (top + bottom) / 2), "Separation r (m)", fill="#111111", anchor="mm", font=axis_font)
    image.save(path)
