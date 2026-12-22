import csv
from pathlib import Path


DATA_PATH = Path(__file__).resolve().parent.parent / "data/source.csv"


def load_data(path=DATA_PATH):
    """Читает CSV-файл и возвращает список композиций."""
    tracks = []

    with open(path, encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            bpm = int(row["bpm"]) if row["bpm"] else None

            if bpm == 0:
                bpm = None

            track = {
                "title": row["title"],
                "artist": row["artist"],
                "genre": row["top genre"],
                "year": int(row["year"]),
                "duration": int(row["dur"]),
                "bpm": bpm,
                "energy": int(row["nrgy"]),
            }

            tracks.append(track)

    return tracks


if __name__ == "__main__":
    tracks = load_data()

    print("Количество композиций:", len(tracks))
    print("Первая композиция:", tracks[0])