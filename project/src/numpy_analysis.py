import numpy as np
from load_data import load_data


def main():
    tracks = load_data()

    values = np.array([
        track["duration"] for track in tracks
    ])

    print("Форма массива:", values.shape)
    print("Средняя длительность:", values.mean())
    print("Максимальная длительность:", values.max())

    above_average = values[values > values.mean()]

    print("Композиций выше средней длительности:",
          len(above_average))

    table = np.array([
        [track["duration"], track["bpm"]]
        for track in tracks
        if track["bpm"] is not None
    ])

    print("\nФорма двумерного массива:", table.shape)

    print("Первые три строки:")
    print(table[:3, :2])


if __name__ == "__main__":
    main()