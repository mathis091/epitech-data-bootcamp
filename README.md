# Epitech Data Bootcamp

> Ten days of hands-on data work in Python: from plain OOP to pandas, databases, REST APIs, web scraping, visualization and machine learning.

![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?logo=jupyter&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?logo=numpy&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?logo=scikitlearn&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?logo=flask&logoColor=white)
![MongoDB](https://img.shields.io/badge/MongoDB-47A248?logo=mongodb&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?logo=sqlite&logoColor=white)

![Michelin-starred restaurants in New York (folium map, day 05)](docs/assets/d05-michelin-nyc-map.png)

## Overview

This repository gathers the work done during the **Epitech Data Bootcamp** (second year, Bachelor). Each folder `d01` to `d10` is one day of the bootcamp, imported with its full original git history. Every day is a set of small, automatically graded tasks (`taskXX.py` files or a `notebook.ipynb`) built around one data topic.

## What was learned, day by day

| Day | Topic | What was built |
|-----|-------|----------------|
| [`d01`](d01) | Python basics | A personal `Budget` manager: printing and sorting transactions, a `Budget` class, loading/saving transactions from JSON, per-category transactions, and an interactive CLI (`argparse` + menu) to check the balance, add transactions and view history. |
| [`d02`](d02) | OOP and unit testing | `Athlete` and `Competition` classes (records, ranking, exclusion), inheritance (`SoccerAthlete`, `FighterAthlete`, `MMAFighterAthlete`), abstract base classes (`abc`), a points-based athlete sort, and a `unittest` test file for every task. |
| [`d03`](d03) | NoSQL with MongoDB | Importing Nobel Prize JSON data into MongoDB with `pymongo`, `mongoengine` document models (`Prize`, `Laureate`, `Country`), and queries: categories, laureates, shared Peace prizes, French laureates, multiple winners, country x category matrix. |
| [`d04`](d04) | REST APIs | Calling the Microsoft Graph API with `requests` and a bearer token: connection check, user mail, group count, paginated group listing (`@odata.nextLink`), joined Teams. |
| [`d05`](d05) | Data analysis and visualization | Jupyter notebook on stock, penguins and Michelin datasets: `pandas` exploration and filtering, `matplotlib` / `seaborn` line, count, scatter, histogram/KDE, heatmap and pair plots, `folium` interactive maps, and a `wordcloud`. |
| [`d06`](d06) | pandas + Flask API | Analysis of French real-estate transactions (`real_estate.csv`): departments, towns, average prices, filtered price queries, price per m² statistics and monthly activity, exposed through a `Flask` REST API. |
| [`d07`](d07) | SQL with SQLite and SQLAlchemy | Designing a relational schema for Nobel Prize data, loading JSON into `sqlite3` (categories, countries, laureates, prizes), SQL queries with `JOIN` / `GROUP BY` / `HAVING`, and an `SQLAlchemy` ORM model. |
| [`d08`](d08) | Web scraping | `requests` + `BeautifulSoup` helpers with retries and a custom User-Agent: page titles, paragraphs, links, image downloads, a random Wikipedia walk, Wikipedia tables to `pandas` DataFrames and bar charts, and a paginated scraper for books.toscrape.com exported to JSON. |
| [`d09`](d09) | Machine learning: binary classification | `scikit-learn` on the Iris dataset: `LinearSVC`, stratified K-fold cross-validation, confusion matrix, precision / recall / F1, precision-recall and ROC curves, AUC, and tuning of the `C` hyperparameter. |
| [`d10`](d10) | Machine learning: multi-class | k-nearest neighbors (`KNeighborsClassifier`) on Iris, with confusion matrix and macro-averaged precision and recall. |

## Tech stack

- **Language:** Python 3 (developed with Python 3.13)
- **Data:** pandas, NumPy
- **Visualization:** matplotlib, seaborn, folium, wordcloud
- **Databases:** MongoDB (pymongo, mongoengine), SQLite (sqlite3, SQLAlchemy)
- **Web:** Flask, requests, BeautifulSoup
- **Machine learning:** scikit-learn
- **Tooling:** Jupyter notebooks, unittest

## Project structure

```
epitech-data-bootcamp/
├── d01/   # Budget manager (JSON + CLI)          task01..07.py, transactions.json
├── d02/   # OOP athletes and competitions         task00..08.py + taskXX_unit-tests.py
├── d03/   # MongoDB Nobel Prize queries           task00..07.py, data/*.json
├── d04/   # Microsoft Graph API                   task00..04.py
├── d05/   # Data visualization notebook           notebook.ipynb, *.csv, generated plots and maps
├── d06/   # Real-estate analysis + Flask API      task00..09.py, real_estate.csv
├── d07/   # SQLite / SQLAlchemy Nobel database    task00..12.py, nobels.json, nobel.db
├── d08/   # Web scraping                          task00..10.py
├── d09/   # Binary classification notebook        notebook.ipynb
├── d10/   # k-NN classification notebook          notebook.ipynb
└── docs/assets/   # README images
```

## Getting started

### Prerequisites

- Python 3.10 or newer (some files use `int | None` type hints)
- Jupyter (for days 05, 09 and 10)
- A local MongoDB server on `localhost:27017` (day 03 only)
- An internet connection (days 04 and 08)

### Installation

There is no `requirements.txt`; install the libraries used across the days:

```bash
git clone https://github.com/mathis091/epitech-data-bootcamp.git
cd epitech-data-bootcamp

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

pip install pandas numpy matplotlib seaborn folium wordcloud jupyter \
            scikit-learn flask requests beautifulsoup4 lxml \
            pymongo mongoengine sqlalchemy
```

### Running

Tasks import each other by file name (`from task00 import ...`), so run them **from inside the day folder**.

**Day 01 - interactive budget CLI**

```bash
cd d01
python task07.py transactions.json
```

**Day 02 - unit tests**

```bash
cd d02
python task04_unit-tests.py
```

**Day 03 - import the Nobel data into MongoDB** (requires a running MongoDB on `localhost:27017`)

```bash
cd d03
python task01.py
```

**Day 04 - Microsoft Graph** (the functions take an access token, for example read from an environment variable)

```bash
export MY_TOKEN=your_access_token
```

**Day 06 - real-estate REST API**

```bash
cd d06
python task06.py   # or task09.py for the analysis endpoints
```

**Days 05, 09, 10 - notebooks**

```bash
jupyter notebook d05/notebook.ipynb
```

## Usage examples

**Budget CLI (day 01)**

```
Choose between:
1 - consult my balance
2 - add new transaction
3 - consult your transactions history
4 - quit
> 1
```

**Real-estate API (day 06)** - Flask serves on `http://127.0.0.1:5000` by default.

`task06.py`:

```bash
curl http://127.0.0.1:5000/departments
curl http://127.0.0.1:5000/towns/974
curl "http://127.0.0.1:5000/prices/departments/974?room_min=2&room_max=4&sq_min=30&sq_max=120"
curl http://127.0.0.1:5000/prices/departments/974/towns/97415
```

`task09.py`:

```bash
curl "http://127.0.0.1:5000/analysis/price-per-sqm?department=974&property_type=Appartement"
curl "http://127.0.0.1:5000/analysis/monthly-activity?department=974&mutation_type=Vente"
```

**SQLite queries (day 07)**

```python
from task07 import multiple_prizes
print(multiple_prizes("nobel.db"))
```

**Web scraping (day 08)**

```python
from task02 import scrape_title
print(scrape_title("en.wikipedia.org/wiki/Python_(programming_language)"))
```

## Screenshots

All visuals below were produced by the bootcamp notebooks.

| | |
|---|---|
| ![Stock open, close, high and low prices](docs/assets/d05-stock-ohlc.png) | ![Penguins flipper length vs body mass](docs/assets/d05-penguins-scatter.png) |
| **d05** - Stock open / close prices with daily highs and lows (first 42 days) | **d05** - Penguins: flipper length vs body mass by species |
| ![Correlation heatmap of penguin measurements](docs/assets/d05-penguins-correlation.png) | ![Top Michelin cuisines and regions](docs/assets/d05-michelin-top-cuisines-regions.png) |
| **d05** - Correlation heatmap of penguin measurements | **d05** - Top Michelin cuisines and regions |
| ![Word cloud of Michelin restaurant names](docs/assets/d05-michelin-wordcloud.png) | ![Iris sepal length vs sepal width](docs/assets/d09-iris-sepal-scatter.png) |
| **d05** - Word cloud of Michelin restaurant names | **d09** - Iris dataset: sepal length vs sepal width |

## Authors

- **mathis091** ([@mathis091](https://github.com/mathis091))

## Context

This is a school project from **Epitech Montpellier** (Bachelor, promo 2028), made during the second-year Data Bootcamp (February 2026). Each day's subject and automated grading were provided by Epitech; the code in this repository is the student's own work.
