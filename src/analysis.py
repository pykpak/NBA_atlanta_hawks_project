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
