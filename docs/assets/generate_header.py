# SPDX-License-Identifier: AGPL-3.0-or-later
# Commercial license available
# © Concepts 1996–2026 Miroslav Šotek. All rights reserved.
# © Code 2020–2026 Miroslav Šotek. All rights reserved.
# ORCID: 0009-0009-3560-0851
# Contact: www.anulum.li | protoscience@anulum.li
# SCPN Z-Pinch Core — repository header artwork generator

"""Generate the two alternative header images (1280x640) for this repository.

Both images are original generated artwork derived from this repository's
own domain surface — the static-versus-sheared-flow class invariant and
the Bennett temperature window the configuration model checks. The
right-hand text panel states only facts backed by the repository itself.

Outputs (written next to this script):

- ``repo_header_shear_classes.png`` — the static class beside the
  flow-stabilised class with its velocity profile.
- ``repo_header_bennett_window.png`` — the Bennett balance with the
  declared plasma window and flagged points.

The README header image ``repo_header.png`` is supplied artwork, described
by ``repo_header.xmp``; this script does not write it.

Generation-time tooling only: requires ``numpy`` and ``matplotlib``,
which are deliberately not part of the pinned development lock. Run as
``python3 docs/assets/generate_header.py`` from the repository root.
The output is deterministic (fixed geometry, no random input).
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import numpy as np

OUT_DIR = Path(__file__).resolve().parent

BG = "#00050a"
CYAN = "#00ccff"
MAGENTA = "#ff00ff"
STEEL = "#334466"
PROBE = "#66aaff"
RED = "#ff3366"
GREEN = "#3ddc84"

WIDTH_IN, HEIGHT_IN, DPI = 12.8, 6.4, 100

TITLE_METRICS: list[tuple[str, str]] = [
    ("Device Configurations", "z_pinch · sheared_flow_z_pinch"),
    ("Shear Invariant", "static = zero shear · sheared stabilised"),
    ("Reference", "Shumlak-Hartman, PRL 75 (1995) 3285"),
    ("Bennett Window", "temperature outside window flagged"),
    ("Plan Envelope", "v1.1.0 · synthetic · review-only"),
    ("Quality Gates", "100% branch cov · mypy --strict"),
]


def _pyplot() -> Any:
    """Return pyplot configured for headless Agg rendering."""
    import matplotlib as mpl

    mpl.use("Agg")
    import matplotlib.pyplot as plt

    return plt


def _glow_cmap() -> Any:
    """Build the family glow colormap (deep navy to cyan)."""
    from matplotlib.colors import LinearSegmentedColormap

    return LinearSegmentedColormap.from_list(
        "scpn_glow",
        ["#00050a", "#001428", "#002d55", "#005588", "#0088bb", "#00ccff"],
    )


def _text_panel(fig: Any, subtitle: str) -> None:
    """Draw the family right-hand text panel onto ``fig``."""
    ax = fig.add_axes([0.62, 0.0, 0.38, 1.0], facecolor=BG)
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.text(
        0.08,
        0.84,
        "SCPN",
        color="white",
        fontsize=36,
        fontweight="bold",
        fontfamily="monospace",
        alpha=0.95,
    )
    ax.text(
        0.08,
        0.74,
        "Z-PINCH CORE",
        color="white",
        fontsize=28,
        fontweight="bold",
        fontfamily="monospace",
        alpha=0.95,
    )
    ax.text(
        0.08,
        0.66,
        subtitle,
        color=CYAN,
        fontsize=11,
        fontfamily="monospace",
        alpha=0.85,
    )
    ax.plot([0.08, 0.85], [0.615, 0.615], color=STEEL, lw=0.8, alpha=0.5)
    y = 0.55
    for label, value in TITLE_METRICS:
        ax.text(
            0.08,
            y,
            f"▸ {label}",
            color="#6688aa",
            fontsize=9,
            fontfamily="monospace",
            alpha=0.9,
        )
        ax.text(
            0.10,
            y - 0.030,
            value,
            color="#99bbdd",
            fontsize=8,
            fontfamily="monospace",
            alpha=0.7,
        )
        y -= 0.072
    ax.text(
        0.08,
        0.06,
        "© 1996–2026 Miroslav Šotek",
        color="#445566",
        fontsize=7,
        fontfamily="monospace",
        alpha=0.6,
    )
    ax.text(
        0.08,
        0.03,
        "anulum.li | AGPL-3.0",
        color="#445566",
        fontsize=7,
        fontfamily="monospace",
        alpha=0.5,
    )


def _art_axes(fig: Any) -> Any:
    """Return the borderless left-hand art axes of ``fig``."""
    ax = fig.add_axes([0.0, 0.0, 0.68, 1.0], facecolor=BG)
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)
    return ax


# House PNG metadata of every output: no tool name; ``Software: None`` drops
# the entry the plotting library would add.
HOUSE_METADATA: dict[str, tuple[str, str]] = {
    "repo_header_bennett_window.png": (
        "SCPN-Z-PINCH-CORE — alternative header image (bennett window)",
        "The Bennett balance with the declared plasma window and flagged points.",
    ),
    "repo_header_shear_classes.png": (
        "SCPN-Z-PINCH-CORE — alternative header image (shear classes)",
        "The static class beside the flow-stabilised class with its velocity profile.",
    ),
}
HOUSE_AUTHOR = "Miroslav Šotek, ANULUM"
HOUSE_COPYRIGHT = (
    "Concepts 1996-2026 Miroslav Šotek. All rights reserved.; Code 2020-2026 Miroslav "
    "Šotek. All rights reserved. Licence AGPL-3.0-or-later; commercial licensing: "
    "protoscience@anulum.li."
)
HOUSE_COMMENT = (
    "SCPN Reactor Systems figure. Repository: "
    "https://github.com/anulum/scpn-z-pinch-core"
)


def _house_metadata(name: str) -> dict[str, str | None]:
    """Return the house PNG metadata of output ``name``, in the house order."""
    title, description = HOUSE_METADATA[name]
    return {
        "Title": title,
        "Author": HOUSE_AUTHOR,
        "Description": description,
        "Copyright": HOUSE_COPYRIGHT,
        "Comment": HOUSE_COMMENT,
        "Software": None,
    }


def _save(fig: Any, plt: Any, name: str) -> None:
    """Save ``fig`` to ``name`` inside the assets directory and close it."""
    target = OUT_DIR / name
    fig.savefig(
        target,
        dpi=DPI,
        facecolor=BG,
        bbox_inches="tight",
        pad_inches=0,
        metadata=_house_metadata(name),
    )
    plt.close(fig)
    print(f"generated {target}")


def column_glow(
    ax: Any,
    centre_x: float,
    half_width: float,
    y_bottom: float,
    y_top: float,
    taper: float = 0.0,
) -> None:
    """Draw a vertical glowing plasma column."""
    grid_x = np.linspace(centre_x - 3.2 * half_width, centre_x + 3.2 * half_width, 160)
    grid_y = np.linspace(y_bottom, y_top, 200)
    mesh_x, mesh_y = np.meshgrid(grid_x, grid_y)
    width = half_width * (
        1.0 - taper * np.abs(mesh_y - (y_bottom + y_top) / 2) / ((y_top - y_bottom) / 2)
    )
    rho = np.abs(mesh_x - centre_x) / width
    ax.contourf(
        mesh_x,
        mesh_y,
        np.exp(-rho * 1.8),
        levels=30,
        cmap=_glow_cmap(),
        alpha=0.85,
    )


def generate_shear_classes() -> None:
    """Generate ``repo_header_shear_classes.png``: the class split."""
    plt = _pyplot()
    fig = plt.figure(figsize=(WIDTH_IN, HEIGHT_IN), dpi=DPI, facecolor=BG)
    ax = _art_axes(fig)
    ax.set_xlim(0, 10)
    ax.set_ylim(-3.2, 3.2)

    axial = np.linspace(-2.3, 2.3, 300)
    ripple = 0.42 + 0.10 * np.sin(4.2 * axial)
    grid_x = np.linspace(0.9, 3.9, 120)
    mesh_x, mesh_y = np.meshgrid(grid_x, axial)
    rho = np.abs(mesh_x - 2.4) / (0.42 + 0.10 * np.sin(4.2 * mesh_y))
    ax.contourf(
        mesh_x,
        mesh_y,
        np.exp(-rho * 1.8),
        levels=24,
        cmap=_glow_cmap(),
        alpha=0.8,
    )
    ax.plot(2.4 - ripple, axial, color=CYAN, lw=1.4, alpha=0.85)
    ax.plot(2.4 + ripple, axial, color=CYAN, lw=1.4, alpha=0.85)
    ax.text(
        2.4,
        2.7,
        "z_pinch · zero shear declared",
        color="#99bbdd",
        fontsize=8.5,
        fontfamily="monospace",
        ha="center",
        alpha=0.95,
    )
    ax.text(
        2.4,
        -2.75,
        "static class · m=0 ripple illustrated",
        color="#445566",
        fontsize=7.5,
        fontfamily="monospace",
        ha="center",
    )

    column_glow(ax, 7.4, 0.42, -2.3, 2.3)
    ax.plot([7.0, 7.0], [-2.3, 2.3], color=CYAN, lw=1.4, alpha=0.85)
    ax.plot([7.8, 7.8], [-2.3, 2.3], color=CYAN, lw=1.4, alpha=0.85)
    profile = ((7.08, 0.55), (7.22, 0.85), (7.4, 1.15), (7.58, 0.85), (7.72, 0.55))
    for arrow_x, length in profile:
        ax.annotate(
            "",
            xy=(arrow_x, 0.2 + length),
            xytext=(arrow_x, 0.2),
            arrowprops={"arrowstyle": "->", "color": GREEN, "lw": 1.2, "alpha": 0.85},
        )
    ax.text(
        7.4,
        1.75,
        "v_z(r) · sheared axial flow",
        color=GREEN,
        fontsize=8,
        fontfamily="monospace",
        ha="center",
        alpha=0.95,
    )
    ax.text(
        7.4,
        2.7,
        "sheared_flow_z_pinch · stabilised",
        color="#99bbdd",
        fontsize=8.5,
        fontfamily="monospace",
        ha="center",
        alpha=0.95,
    )
    ax.text(
        7.4,
        -2.75,
        "Shumlak-Hartman, PRL 75 (1995) 3285",
        color="#445566",
        fontsize=7.5,
        fontfamily="monospace",
        ha="center",
    )

    ax.plot([5.0, 5.0], [-2.5, 2.5], color=STEEL, lw=0.8, alpha=0.4)
    _text_panel(fig, "Two Classes Split By Flow Shear")
    _save(fig, plt, "repo_header_shear_classes.png")


def generate_bennett_window() -> None:
    """Generate ``repo_header_bennett_window.png``: the checked window."""
    plt = _pyplot()
    fig = plt.figure(figsize=(WIDTH_IN, HEIGHT_IN), dpi=DPI, facecolor=BG)
    ax = _art_axes(fig)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)

    ax.plot([1.0, 9.2], [1.7, 1.7], color=STEEL, lw=1.0, alpha=0.7)
    ax.plot([1.0, 1.0], [1.7, 9.1], color=STEEL, lw=1.0, alpha=0.7)
    ax.text(
        8.85,
        1.25,
        "pinch current I",
        color="#8899bb",
        fontsize=9.5,
        fontfamily="monospace",
        ha="right",
    )
    ax.text(
        1.15,
        8.85,
        "Bennett T",
        color="#8899bb",
        fontsize=9.5,
        fontfamily="monospace",
    )

    current = np.linspace(0.0, 1.0, 300)
    px = 1.0 + 8.0 * current
    py = 1.7 + 6.9 * current**2
    ax.plot(px, py, color=CYAN, lw=2.6, alpha=0.95)
    ax.fill_between(px, py, 1.7, color=CYAN, alpha=0.05)
    ax.text(
        6.0,
        7.6,
        "T ∝ I² / N",
        color=CYAN,
        fontsize=10,
        fontfamily="monospace",
        alpha=0.95,
    )

    y_low = 1.7 + 6.9 * 0.25
    y_high = 1.7 + 6.9 * 0.65
    ax.fill_between([1.0, 9.0], y_low, y_high, color=GREEN, alpha=0.07)
    for level in (y_low, y_high):
        ax.plot(
            [1.0, 9.0],
            [level, level],
            color=GREEN,
            lw=1.0,
            alpha=0.6,
            ls=(0, (5, 3)),
        )
    ax.text(
        1.25,
        (y_low + y_high) / 2,
        "declared plasma window",
        color=GREEN,
        fontsize=8,
        fontfamily="monospace",
        va="center",
        alpha=0.9,
    )

    points = ((0.60, True), (0.88, False), (0.30, False))
    for fraction, inside in points:
        mark_x = 1.0 + 8.0 * fraction
        mark_y = 1.7 + 6.9 * fraction**2
        if inside:
            ax.plot(mark_x, mark_y, "o", color=GREEN, ms=7, alpha=0.95)
        else:
            ax.plot(
                mark_x,
                mark_y,
                "x",
                color=RED,
                ms=9,
                mew=2.2,
                alpha=0.95,
            )
    ax.text(
        7.55,
        7.35,
        "flagged",
        color=RED,
        fontsize=8,
        fontfamily="monospace",
        ha="right",
        alpha=0.9,
    )

    ax.text(
        5.0,
        0.75,
        "declared Bennett temperature checked against the declared window",
        color="#445566",
        fontsize=8,
        fontfamily="monospace",
        ha="center",
    )
    _text_panel(fig, "Pinch Balance Inside A Checked Window")
    _save(fig, plt, "repo_header_bennett_window.png")


if __name__ == "__main__":
    generate_shear_classes()
    generate_bennett_window()
