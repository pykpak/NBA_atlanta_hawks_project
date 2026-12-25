from pathlib import Path
import csv

# Путь к корневой папке проекта
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Путь к исходному CSV-файлу
CSV_PATH = PROJECT_DIR / "data" / "source.csv"

# Столбцы, которые обязательно должны присутствовать
REQUIRED_COLUMNS = [
    "GAME_ID",
    "GAME_DATE",
    "WL",
    "PTS",
    "REB",
    "AST",
    "FG3M",
    "SEASON"
]

def load_data():
    """Читает CSV-файл и возвращает список словарей."""

    if not CSV_PATH.exists():
        raise FileNotFoundError(
            f"Файл не найден: {CSV_PATH}"
        )

    rows = []

    with open(
        CSV_PATH,
        "r",
        encoding="utf-8-sig",
        newline=""
    ) as file:

        reader = csv.DictReader(file)

        if reader.fieldnames is None:
            raise ValueError("CSV-файл пустой или не содержит заголовков.")

        missing_columns = [
            column
            for column in REQUIRED_COLUMNS
            if column not in reader.fieldnames
        ]

        if missing_columns:
            raise ValueError(
                f"В CSV отсутствуют столбцы: {missing_columns}"
            )

        for line_number, row in enumerate(reader, start=2):

            # Пропускаем полностью пустые строки
            if not row or all(
                value is None or value.strip() == ""
                for value in row.values()
            ):
                continue

            # Проверяем обязательные значения
            for column in REQUIRED_COLUMNS:
                value = row.get(column)

                if value is None or value.strip() == "":
                    raise ValueError(
                        f"Пустое значение в строке {line_number}, "
                        f"столбец {column}"
                    )

            rows.append(row)

    if not rows:
        raise ValueError("В CSV-файле нет записей.")

    return rows