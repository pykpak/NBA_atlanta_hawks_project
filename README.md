# Анализ результативности баскетбольной команды Atlanta Hawks

Егиазарян Артур MM-6

## Тема проекта

Анализ результативности баскетбольной команды Atlanta Hawks в NBA за 2015–2026 годы.

## Исследовательский вопрос

Чем отличаются показатели результативности, подборов и передач Atlanta Hawks в победных и проигранных матчах и как менялась результативность команды по сезонам?

## Источник данных

https://github.com/jordanjasonclifford/nba_machine_learning/blob/main/to_games_csvs/atl_games_2015_2026.csv

Файл содержит статистику матчей Atlanta Hawks.

## Используемые показатели

- PTS — набранные очки.
- REB — подборы.
- AST — передачи.
- FG3M — успешные трёхочковые броски.
- WL — результат матча.
- SEASON — сезон.
- GAME_DATE — дата матча.

## Используемые технологии

- Python
- CSV
- NumPy
- Matplotlib
- Git и GitHub
- Yandex DataLens

## Структура проекта


NBA_atlanta_hawks_project/
├── README.md
├── data/
│   └── source.csv
├── src/
│   ├── load_data.py
│   └── analysis.py
├── results/
│   └── answers.txt
├── charts/
└── dashboard/
    ├── LINK.txt
    └── dashboard.png


## Результаты

Результаты расчётов находятся в results/answers.txt.

Четыре графика находятся в папке charts/.

Интерактивный дашборд находится в Yandex DataLens.

Публичная ссылка на дашборд сохранена в dashboard/LINK.txt.