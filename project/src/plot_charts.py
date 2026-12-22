from pathlib import Path
import matplotlib.pyplot as plt

from load_data import load_data
from analysis import group_tracks, duration_by_group, average_duration


CHARTS = Path(__file__).resolve().parent.parent / "charts"


def save_chart(fig, filename):
    """Сохраняет график в PNG."""
    CHARTS.mkdir(exist_ok=True)
    fig.savefig(CHARTS / filename, dpi=160, bbox_inches="tight")
    plt.close(fig)


def plot_by_year(tracks):
    """Строит график средней длительности по годам."""
    data = duration_by_group(tracks, "year")

    years = sorted(data)
    values = [data[year] for year in years]

    fig, ax = plt.subplots(figsize=(10, 5))

    ax.plot(years, values, marker="o", color="#2563eb")
    ax.set_title("Средняя длительность композиций по годам")
    ax.set_xlabel("Год")
    ax.set_ylabel("Длительность, с")
    ax.set_xticks(years)
    ax.grid(alpha=0.25)

    save_chart(fig, "by_year.png")
