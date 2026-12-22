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


def plot_by_genre(tracks):
    """Строит столбчатую диаграмму по жанрам."""
    groups = group_tracks(tracks, "genre")

    genres = sorted(
        groups,
        key=lambda genre: len(groups[genre]),
        reverse=True
    )[:10]

    values = [
        average_duration(groups[genre])
        for genre in genres
    ]

    fig, ax = plt.subplots(figsize=(12, 6))

    ax.bar(genres, values, color="#2563eb")
    ax.set_title("Средняя длительность по 10 наиболее представленным жанрам")
    ax.set_xlabel("Жанр")
    ax.set_ylabel("Средняя длительность, с")
    ax.set_ylim(bottom=0)
    ax.tick_params(axis="x", labelrotation=35)

    plt.setp(ax.get_xticklabels(), ha="right")

    ax.grid(axis="y", alpha=0.25)

    save_chart(fig, "by_genre.png")


def plot_histogram(tracks):
    """Строит распределение длительности композиций."""
    values = [track["duration"] for track in tracks]

    fig, ax = plt.subplots(figsize=(10, 5))

    ax.hist(values, bins=15, color="#16a34a", edgecolor="white")
    ax.set_title("Распределение длительности композиций")
    ax.set_xlabel("Длительность, с")
    ax.set_ylabel("Количество композиций")
    ax.grid(axis="y", alpha=0.25)

    save_chart(fig, "histogram.png")
