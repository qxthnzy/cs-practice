from pathlib import Path
from load_data import load_data


def average(values):
    """Вычисляет среднее арифметическое."""
    return sum(values) / len(values)


def average_duration(tracks):
    """Вычисляет среднюю длительность композиций."""
    durations = [track["duration"] for track in tracks]
    return average(durations)


def average_bpm(tracks):
    """Вычисляет средний темп композиций."""
    values = [
        track["bpm"]
        for track in tracks
        if track["bpm"] is not None
    ]

    return average(values)

def group_tracks(tracks, key):
    """Группирует композиции по выбранному полю."""
    groups = {}

    for track in tracks:
        value = track[key]

        if value not in groups:
            groups[value] = []

        groups[value].append(track)

    return groups


def duration_by_group(tracks, key):
    """Вычисляет среднюю длительность по группам."""
    groups = group_tracks(tracks, key)
    result = {}

    for name, items in groups.items():
        result[name] = average_duration(items)

    return result

def average_beats(tracks):
    """Вычисляет среднее приблизительное количество долей."""
    beats = [
        track["bpm"] * track["duration"] / 60
        for track in tracks
        if track["bpm"] is not None
    ]

    return average(beats)


def main():
    tracks = load_data()

    genres = group_tracks(tracks, "genre")
    genre_durations = duration_by_group(tracks, "genre")
    year_durations = duration_by_group(tracks, "year")

    longest_genre = max(genre_durations, key=genre_durations.get)

    results = [
        f"Количество композиций: {len(tracks)}",
        f"Средняя длительность: {average_duration(tracks):.2f} с",
        f"Средний темп: {average_bpm(tracks):.2f} BPM",
        "",
        f"Жанр с наибольшей средней длительностью: {longest_genre}",
        f"Средняя длительность: {genre_durations[longest_genre]:.2f} с",
        f"Количество композиций жанра: {len(genres[longest_genre])}",
        "",
        "Средняя длительность по годам:",
    ]

    for year in sorted(year_durations):
        results.append(f"{year}: {year_durations[year]:.2f} с")

    results.append("\nСравнение жанров:")

    for genre in ["pop", "dance pop"]:
        items = genres[genre]

        results.append(
            f"{genre}: "
            f"{average_duration(items):.2f} с, "
            f"{average_bpm(items):.2f} BPM"
        )

    results.append(
        f"\nСреднее количество долей: {average_beats(tracks):.2f}"
    )

    output = "\n".join(results)

    print(output)

    path = Path(__file__).resolve().parent.parent / "results/answers.txt"
    path.write_text(output + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()