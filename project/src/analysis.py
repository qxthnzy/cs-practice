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