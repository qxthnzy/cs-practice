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


if __name__ == "__main__":
    main()