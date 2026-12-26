"""Matplotlib figures. All quantum values come from the ``quantum`` package.

Figures are created with ``Figure`` rather than ``pyplot``: this avoids
shared global state and memory leaks in a long-running web app.
"""

from __future__ import annotations

from collections.abc import Sequence

import numpy as np
from matplotlib.figure import Figure

from components.theme import CYAN, GRID, MUTED, NAVY, TEXT, VIOLET
from quantum.bloch_sphere import bloch_coordinates
from quantum.measurements import MeasurementResult
from quantum.states import QubitState

BASIS_LABELS = (r"$|0\rangle$", r"$|1\rangle$")


def _bar_axes(y_label: str, y_max: float) -> tuple:
    """Create themed figure and axes for a two-outcome bar chart."""
    figure = Figure(figsize=(5.5, 3.6), facecolor=NAVY, layout="constrained")
    axes = figure.add_subplot()
    axes.set_facecolor(NAVY)
    axes.set_ylabel(y_label, color=TEXT)
    axes.set_ylim(0, y_max)
    axes.tick_params(colors=TEXT, labelsize=11)
    axes.spines[["top", "right"]].set_visible(False)
    axes.spines[["left", "bottom"]].set_color(GRID)
    axes.yaxis.grid(True, color=GRID, linewidth=0.6)
    axes.set_axisbelow(True)
    return figure, axes


def probability_chart(state: QubitState) -> Figure:
    """Bar chart of the theoretical probabilities as percentages."""
    percentages = [100 * p for p in state.probabilities()]
    figure, axes = _bar_axes("Probability (%)", 112)
    bars = axes.bar(BASIS_LABELS, percentages, width=0.55,
                    color=[CYAN, VIOLET])
    axes.bar_label(
        bars, labels=[f"{p:.2f}%" for p in percentages], color=TEXT, padding=3
    )
    return figure


def measurement_histogram(
    state: QubitState, result: MeasurementResult
) -> Figure:
    """Observed counts next to the expected counts, shots * P."""
    expected = [result.shots * p for p in state.probabilities()]
    observed = [result.count_0, result.count_1]
    figure, axes = _bar_axes("Counts", 1.25 * max(*expected, *observed))
    positions = np.arange(2)
    width = 0.36
    bars = axes.bar(
        positions - width / 2, observed, width, color=CYAN, label="Simulated"
    )
    axes.bar(
        positions + width / 2, expected, width, color=VIOLET,
        label="Expected (theory)",
    )
    axes.bar_label(bars, color=TEXT, padding=3)
    axes.set_xticks(positions, BASIS_LABELS)
    axes.legend(loc="lower center", bbox_to_anchor=(0.5, 1.0), ncols=2,
                frameon=False, labelcolor=TEXT)
    return figure


def bloch_sphere_figure(
    states: Sequence[tuple[str, QubitState]],
    elevation: float = 20,
    azimuth: float = 30,
) -> Figure:
    """Draw up to two (label, state) pairs as vectors on the Bloch sphere."""
    figure = Figure(figsize=(6, 6), facecolor=NAVY)
    axes = figure.add_subplot(projection="3d")
    axes.set_facecolor(NAVY)

    _draw_sphere(axes)
    _draw_equatorial_plane(axes)
    _draw_axes(axes)

    for (label, state), colour in zip(states, (CYAN, VIOLET)):
        x, y, z = bloch_coordinates(state)
        axes.quiver(
            0, 0, 0, x, y, z, color=colour, linewidth=2.8,
            arrow_length_ratio=0.12,
        )
        axes.scatter([x], [y], [z], color=colour, s=45, label=label,
                     depthshade=False)

    axes.legend(
        loc="upper left", facecolor=NAVY, edgecolor=GRID, labelcolor=TEXT
    )
    axes.set_xlim(-1.1, 1.1)
    axes.set_ylim(-1.1, 1.1)
    axes.set_zlim(-1.1, 1.1)
    axes.set_box_aspect((1, 1, 1), zoom=1.15)  # equal scales: a true sphere
    axes.view_init(elev=elevation, azim=azimuth)
    axes.set_axis_off()
    figure.subplots_adjust(left=0, right=1, bottom=0, top=1)
    return figure


def _draw_sphere(axes) -> None:
    """Faint wireframe of the unit sphere."""
    u, v = np.meshgrid(np.linspace(0, 2 * np.pi, 25),
                       np.linspace(0, np.pi, 13))
    axes.plot_wireframe(
        np.cos(u) * np.sin(v), np.sin(u) * np.sin(v), np.cos(v),
        color=GRID, linewidth=0.6, alpha=0.8,
    )


def _draw_equatorial_plane(axes) -> None:
    """Translucent disc z = 0 with its boundary circle."""
    angle = np.linspace(0, 2 * np.pi, 100)
    radius, mesh_angle = np.meshgrid(np.linspace(0, 1, 2), angle)
    axes.plot_surface(
        radius * np.cos(mesh_angle), radius * np.sin(mesh_angle),
        np.zeros_like(radius), color=VIOLET, alpha=0.14, linewidth=0,
    )
    axes.plot(np.cos(angle), np.sin(angle), 0 * angle, color=VIOLET,
              linewidth=1.2)


def _draw_axes(axes) -> None:
    """X, Y, Z axes and the six reference states at their ends."""
    for direction in np.eye(3):
        ends = np.outer([-1.15, 1.15], direction)
        axes.plot(*ends.T, color=MUTED, linewidth=1)

    labels = (
        ((1.38, 0, 0), r"$X\ (|+\rangle)$"),
        ((-1.3, 0, 0), r"$|-\rangle$"),
        ((0, 1.42, 0), r"$Y\ (|{+i}\rangle)$"),
        ((0, -1.32, 0), r"$|{-i}\rangle$"),
        ((0, 0, 1.3), r"$Z\ (|0\rangle)$"),
        ((0, 0, -1.34), r"$|1\rangle$"),
    )
    for position, text in labels:
        axes.text(*position, text, color=TEXT, fontsize=11, ha="center",
                  va="center")
    axes.scatter([0, 0], [0, 0], [1, -1], color=TEXT, s=22, depthshade=False)
