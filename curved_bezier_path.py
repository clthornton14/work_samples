pip install matplotlib numpy


import numpy as np
import matplotlib.pyplot as plt

from matplotlib.collections import LineCollection
from matplotlib.path import Path
from matplotlib.patches import PathPatch
from matplotlib.colors import LinearSegmentedColormap

# -----------------------------
# Figure setup
# -----------------------------

fig, ax = plt.subplots(figsize=(12, 9))

fig.patch.set_facecolor("white")
ax.set_facecolor("white")

ax.set_xlim(0, 12)
ax.set_ylim(0, 10)
ax.set_aspect("equal")
ax.axis("off")

# Blue-to-purple gradient
gradient = LinearSegmentedColormap.from_list(
    "blue_purple",
    ["#0865F5", "#4165FF", "#A65CFA", "#C66AF5"]
)

# -----------------------------
# Arc drawing function
# -----------------------------

def draw_gradient_curve(points, linewidth=9):

    path = Path(
        points,
        [Path.MOVETO,
         Path.CURVE4,
         Path.CURVE4,
         Path.CURVE4]
    )

    patch = PathPatch(path, fill=False)
    ax.add_patch(patch)

    # Generate Bézier curve coordinates
    t = np.linspace(0, 1, 200)

    p0, p1, p2, p3 = points

    curve = (
        (1-t[:, None])**3 * p0 +
        3*(1-t[:, None])**2*t[:, None]*p1 +
        3*(1-t[:, None])*t[:, None]**2*p2 +
        t[:, None]**3*p3
    )

    # Create individual colored line segments
    segments = np.stack(
        [curve[:-1], curve[1:]], axis=1
    )

    lc = LineCollection(
        segments,
        cmap=gradient,
        linewidth=linewidth,
        capstyle="round"
    )

    lc.set_array(t[:-1])
    ax.add_collection(lc)

    return curve


# -----------------------------
# Arc data
# -----------------------------

percentages = [61, 64, 69, 71, 72, 76]

descriptions = [
    "Reduction in expenses\non human resources",
    "Improved customer satisfaction",
    "Faster customer service\nIncreased workforce\nproductivity",
    "Increased capabilities for\ndata collection\nReduction in manual errors",
    "Increased accuracy of work",
    "Improved data quality"
]

# Starting points and control points
arc_data = [
    [(3.3, 7.5), (2.0, 6.3), (2.1, 3.3), (6.0, 2.5)],
    [(3.4, 6.8), (2.5, 5.7), (2.7, 3.0), (6.0, 2.0)],
    [(3.6, 6.2), (3.0, 5.1), (3.3, 2.7), (6.0, 1.6)],
    [(3.9, 5.7), (3.5, 4.8), (3.8, 2.5), (6.0, 1.2)],
    [(4.2, 5.2), (4.0, 4.3), (4.3, 2.3), (6.0, 0.9)],
    [(4.5, 4.8), (4.5, 3.9), (4.8, 2.0), (6.0, 0.6)]
]

# -----------------------------
# Draw arcs and dotted extensions
# -----------------------------

for i, points in enumerate(arc_data):

    points = [np.array(p, dtype=float) for p in points]

    curve = draw_gradient_curve(points, linewidth=9)

    # Dotted extension from arc start toward upper right
    start = points[0]

    dotted_x = np.linspace(start[0], 6.0, 100)
    dotted_y = np.linspace(start[1], start[1] + 0.9, 100)

    ax.plot(
        dotted_x,
        dotted_y,
        linestyle=(0, (1, 3)),
        color="#AFAFAF",
        linewidth=1.5
    )

    ax.scatter(
        dotted_x[-1],
        dotted_y[-1],
        color="#222222",
        s=8,
        zorder=5
    )

    # Percentage labels
    y_position = 2.5 - i * 0.4

    ax.text(
        6.25,
        y_position,
        f"{percentages[i]}%",
        fontsize=17,
        color="#2865F5",
        fontweight="bold",
        va="center"
    )

    # Descriptive labels
    ax.text(
        7.0,
        y_position,
        descriptions[i],
        fontsize=9,
        color="#555555",
        style="italic",
        va="center"
    )


# -----------------------------
# Heading and explanatory text
# -----------------------------

ax.text(
    3.2, 9.1,
    "Key benefits",
    fontsize=12,
    fontweight="bold"
)

ax.text(
    3.2, 8.65,
    "Asked about the specific benefits their organization has experienced,\n"
    "better data quality and greater accuracy led the list.",
    fontsize=9,
    color="#444444"
)

ax.text(
    7.0, 4.5,
    "Percentage of respondents answering\n"
    "either 4 or 5 on a scale of 1–5, with\n"
    "1 being not experiencing and 5 being\n"
    "significantly experiencing",
    fontsize=8,
    color="#555555"
)

ax.text(
    5.5, 0.1,
    "See Figure 9 for complete data.",
    fontsize=8,
    style="italic",
    fontweight="bold"
)

# -----------------------------
# Export
# -----------------------------

plt.savefig(
    "benefits_infographic.png",
    dpi=300,
    bbox_inches="tight",
    facecolor="white"
)

plt.savefig(
    "benefits_infographic.svg",
    bbox_inches="tight"
)

plt.show()
