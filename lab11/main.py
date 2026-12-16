import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

charts = Path("charts")
charts.mkdir(exist_ok=True)


# Задание 1. Посещения библиотеки

days = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
visitors = [42, 55, 61, 58, 76, 33, 18]

fig, ax = plt.subplots(figsize=(8, 4))

ax.plot(days, visitors, marker="o")
ax.set_title("Посещения библиотеки за неделю")
ax.set_xlabel("День недели")
ax.set_ylabel("Посетители, чел.")
ax.grid(True)

fig.tight_layout()
fig.savefig(charts / "01_library.png", dpi=150)
plt.close(fig)


# Задание 2. Выбор факультативов

courses = ["Python", "Английский", "Дизайн", "Робототехника"]
students = [34, 21, 17, 28]

fig, ax = plt.subplots(figsize=(8, 4))

bars = ax.bar(courses, students)
ax.bar_label(bars, padding=3)

ax.set_title("Запись на факультативы")
ax.set_xlabel("Факультатив")
ax.set_ylabel("Студенты, чел.")
ax.set_ylim(0, 40)

fig.tight_layout()
fig.savefig(charts / "02_courses.png", dpi=150)
plt.close(fig)