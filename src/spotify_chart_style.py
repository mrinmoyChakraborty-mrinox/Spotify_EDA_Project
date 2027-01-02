"""Shared Spotify-inspired chart styling used across the project.

All charts in the consolidated notebook import this module so that colours,
fonts, backgrounds, and gridlines stay consistent between team members.
"""

import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

spotify_green = "#1DB954"
soft_green = "#1ED760"
spotify_black = "#121212"
elevated_dark = "#181818"
muted_grey = "#B3B3B3"
muted_blue = "#9DB8D2"
muted_sand = "#D3B078"
text_white = "#FFFFFF"
white = text_white
grid_grey = "#333333"

spotify_series = [spotify_green, muted_blue, muted_sand, muted_grey, soft_green]

spotify_diverging = LinearSegmentedColormap.from_list(
    "spotify_diverging",
    ["#5B8DB8", elevated_dark, spotify_green],
)


def apply_spotify_style():
    """Apply the Spotify Premium dark editorial theme to Matplotlib."""
    plt.rcParams.update(
        {
            "figure.facecolor": spotify_black,
            "savefig.facecolor": spotify_black,
            "axes.facecolor": elevated_dark,
            "axes.edgecolor": grid_grey,
            "axes.labelcolor": muted_grey,
            "axes.titlecolor": text_white,
            "axes.titlesize": 13,
            "axes.titleweight": "bold",
            "axes.labelsize": 11,
            "xtick.color": muted_grey,
            "ytick.color": muted_grey,
            "xtick.labelsize": 10,
            "ytick.labelsize": 10,
            "text.color": text_white,
            "grid.color": grid_grey,
            "grid.alpha": 0.4,
            "legend.facecolor": elevated_dark,
            "legend.edgecolor": grid_grey,
            "legend.labelcolor": muted_grey,
            "font.family": "sans-serif",
            "font.sans-serif": ["Arial", "DejaVu Sans"],
            "figure.dpi": 100,
        }
    )


def save_spotify_chart(path, dpi=300):
    """Apply tight layout and save a chart with the dark background."""
    plt.tight_layout()
    plt.savefig(path, dpi=dpi, facecolor=spotify_black, bbox_inches="tight")
