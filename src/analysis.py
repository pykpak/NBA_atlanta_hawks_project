from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

from load_data import load_data

PROJECT_DIR = Path(__file__).resolve().parent.parent
RESULTS_DIR = PROJECT_DIR / "results"
CHARTS_DIR = PROJECT_DIR / "charts"

def average_by_group(rows, category, column):
    """Считает среднее значение по категориям."""

    groups = {}

    for row in rows:
        key = row[category]
        value = float(row[column])

        groups.setdefault(key, []).append(value)

    return {
        key: sum(values) / len(values)
        for key, values in groups.items()
    }

def write_answers(rows, seasons, outcomes):
    """Сохраняет результаты анализа в answers.txt."""

    points = [float(row["PTS"]) for row in rows]

    wins = sum(row["WL"] == "W" for row in rows)

    lines = [
        "АНАЛИЗ СТАТИСТИКИ ATLANTA HAWKS",
        "=" * 40,
        f"Строк в файле: {len(rows)}",
        f"Общая сумма очков: {sum(points):.0f}",
        f"Среднее количество очков: {np.mean(points):.2f}",
        f"Категория с максимальным средним количеством очков: "
        f"{max(outcomes, key=outcomes.get)}",
        "",
        "СРЕДНЕЕ КОЛИЧЕСТВО ОЧКОВ ПО СЕЗОНАМ"
    ]

    for season, average in sorted(seasons.items()):
        lines.append(f"{season}: {average:.2f}")

    lines.extend(["", "СРАВНЕНИЕ ПОБЕД И ПОРАЖЕНИЙ"])

    for result in ("W", "L"):
        group = [row for row in rows if row["WL"] == result]

        if not group:
            continue

        name = "Победы" if result == "W" else "Поражения"

        lines.append(f"{name} ({len(group)} матчей):")

        for column, title in [
            ("PTS", "Очки"),
            ("REB", "Подборы"),
            ("AST", "Передачи")
        ]:
            average = sum(
                float(row[column]) for row in group
            ) / len(group)

            lines.append(f"  Среднее количество {title.lower()}: {average:.2f}")

    lines.append(f"Доля побед: {wins / len(rows) * 100:.2f}%")

    three_points = [
        float(row["FG3M"]) * 3 for row in rows
    ]

    lines.extend([
        "",
        "ДОПОЛНИТЕЛЬНЫЙ ПОКАЗАТЕЛЬ",
        f"Всего очков за трехочковые: {sum(three_points):.0f}",
        f"Среднее количество очков за трехочковые: "
        f"{np.mean(three_points):.2f}"
    ])

    RESULTS_DIR.mkdir(exist_ok=True)

    result = "\n".join(lines)

    (RESULTS_DIR / "answers.txt").write_text(
        result,
        encoding="utf-8"
    )

    print(result)

def numpy_analysis(rows):
    """Анализирует данные с помощью NumPy."""

    points = np.array(
        [float(row["PTS"]) for row in rows]
    )

    rebounds = np.array(
        [float(row["REB"]) for row in rows]
    )

    print("\nАНАЛИЗ NUMPY")

    print("Форма массива:", points.shape)
    print("Среднее:", points.mean())
    print("Максимум:", points.max())

    above_average = points[points > points.mean()]

    print("Значений выше среднего:", len(above_average))

    table = np.column_stack((points, rebounds))

    print("Форма таблицы:", table.shape)
    print("Первые три строки:")
    print(table[:3, :2])

def create_charts(rows, seasons, outcomes):
    """Строит четыре графика Matplotlib."""

    CHARTS_DIR.mkdir(exist_ok=True)

    # 1. Линейный график
    season_data = sorted(seasons.items())

    plt.figure(figsize=(10, 5))
    plt.plot(
        [x[0] for x in season_data],
        [x[1] for x in season_data],
        marker="o"
    )
    plt.title("Среднее количество очков по сезонам")
    plt.xlabel("Сезон")
    plt.ylabel("Среднее количество очков")
    plt.grid()
    plt.tight_layout()
    plt.savefig(CHARTS_DIR / "points_by_season.png", dpi=160)
    plt.close()

    # 2. Столбчатая диаграмма
    labels = ["Победы", "Поражения"]
    values = [
        outcomes[key]
        for key in ("W", "L")
        if key in outcomes
    ]

    labels = [
        label
        for label, key in zip(labels, ("W", "L"))
        if key in outcomes
    ]

    plt.figure(figsize=(8, 5))
    plt.bar(labels, values)
    plt.title("Среднее количество очков по исходам матчей")
    plt.xlabel("Исход матча")
    plt.ylabel("Количество очков")
    plt.ylim(bottom=0)
    plt.tight_layout()
    plt.savefig(CHARTS_DIR / "points_by_outcome.png", dpi=160)
    plt.close()

    # 3. Гистограмма
    points = [float(row["PTS"]) for row in rows]

    plt.figure(figsize=(8, 5))
    plt.hist(points, bins=15)
    plt.title("Распределение количества очков")
    plt.xlabel("Количество очков")
    plt.ylabel("Количество матчей")
    plt.tight_layout()
    plt.savefig(CHARTS_DIR / "points_distribution.png", dpi=160)
    plt.close()

    # 4. Точечный график
    assists = [float(row["AST"]) for row in rows]

    plt.figure(figsize=(8, 5))
    plt.scatter(assists, points)
    plt.title("Зависимость очков от передач")
    plt.xlabel("Количество передач")
    plt.ylabel("Количество очков")
    plt.grid()
    plt.tight_layout()
    plt.savefig(CHARTS_DIR / "points_vs_assists.png", dpi=160)
    plt.close()

def main():
    rows = load_data()

    print("Количество прочитанных строк:", len(rows))

    seasons = average_by_group(rows, "SEASON", "PTS")
    outcomes = average_by_group(rows, "WL", "PTS")

    write_answers(rows, seasons, outcomes)

    numpy_analysis(rows)

    create_charts(rows, seasons, outcomes)

    print("\nАнализ завершен!")
    print("Результаты находятся в папке results.")
    print("Графики находятся в папке charts.")

if __name__ == "__main__":
    main()