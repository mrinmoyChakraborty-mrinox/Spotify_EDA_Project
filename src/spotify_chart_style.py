"""Shared Spotify chart styling for the consolidated notebook."""
import matplotlib.pyplot as plt
import seaborn as sns

spotify_green = "#1DB954"
muted_grey = "#777777"
muted_blue = "#6096BA"
muted_sand = "#E8BD59"

def apply_spotify_style():
    sns.set_theme(style="darkgrid", rc={
        "figure.facecolor": "#0A0A0A", "axes.facecolor": "#111111",
        "axes.labelcolor": "#C9C9C9", "text.color": "#F7F7F7",
        "xtick.color": "#C9C9C9", "ytick.color": "#C9C9C9",
        "grid.color": "#2A2A2A", "axes.edgecolor": "#303030",
        "axes.prop_cycle": plt.cycler(color=[spotify_green, muted_blue, muted_sand]),
    })
