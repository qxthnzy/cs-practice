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