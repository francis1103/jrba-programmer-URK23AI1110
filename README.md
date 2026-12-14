# Vaigai Parcel Service (VPS)

A courier parcel management and routing CLI application built in Python for the **JRBA Section 2 – Software Programmer Practical Assessment** (`URK23AI1110`).

## Overview

Vaigai Parcel Service (VPS) manages parcel bookings, service pricing, parcel status tracking, road-network shortest-path routing, and billing validation. It includes:

- **Algorithms & Benchmarking** (`algorithms.py`, `bench.py`, `COMPLEXITY.md`): Binary search, stable merge sort, $O(n)$ duplicate detection, top-$k$ heaviest parcel selection, undirected road graph construction, and Dijkstra's shortest-path algorithm.
- **Object-Oriented Domain Models** (`models.py`): Validated `Parcel` hierarchy (`StandardParcel`, `ExpressParcel`, `FragileParcel`), `make_parcel()` factory, `InvalidStatusError`, and `Hub` management.
- **CLI Application** (`vps.py`): Safe CSV booking ingestion (`load_bookings`), summary reporting, JSON export, and town-to-town routing.
- **Billing & Automated Testing** (`billing.py`, `tests/test_vps.py`, `BUGS.md`): Invoice calculations verified with `pytest` and GitHub Actions.

## Technologies Used

- Python 3.10+ (tested on Python 3.13.5)
- Python Standard Library (`csv`, `json`, `argparse`, `sys`, `pathlib`, `math`, `heapq`, `time`, `random`)
- `pytest` (automated test suite)
- GitHub Actions (CI workflow in `.github/workflows/tests.yml`)

## Project Structure

```text
jrba-programmer-URK23AI1110/
├── algorithms.py
├── COMPLEXITY.md
├── bench.py
├── models.py
├── vps.py
├── billing.py
├── BUGS.md
├── README.md
├── requirements.txt
├── .gitignore
├── data/
│   ├── roads.csv
│   └── bookings.csv
├── docs/
│   ├── class_diagram.drawio
│   └── class_diagram.png
├── tests/
│   └── test_vps.py
└── .github/
    └── workflows/
        └── tests.yml
```

## Setup & Installation

### 1. Install Python
Install **Python 3.10 or newer** from [python.org](https://www.python.org/downloads/) and ensure `python` is available on your PATH:

```bash
python --version
```

### 2. Create and Activate a Virtual Environment

On Windows (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

On macOS / Linux:

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

## Usage

### Summary Command
Summarize valid bookings, rejected rows, total charge, and service counts:

```bash
python vps.py summary data/bookings.csv
```

### Export Command
Export valid parcels and rejected rows to a JSON file (creates parent directories automatically):

```bash
python vps.py export data/bookings.csv out/report.json
```

### Route Command
Find the shortest road route between two towns (defaults to `data/roads.csv`, or pass `--roads <file>`):

```bash
python vps.py route Tiruchirappalli Madurai
python vps.py route Tiruchirappalli Rameswaram
python vps.py route Tiruchirappalli Madurai --roads data/roads.csv
```

### Command Reference

| Command | Purpose | Exit code |
| :--- | :--- | :--- |
| `python vps.py summary <bookings_csv>` | Print valid count, rejected count, total charge, and service breakdown | `0` on success, `1` if file is missing |
| `python vps.py export <bookings_csv> <output_json>` | Export valid parcels, rejected rows, and total charge to JSON | `0` on success, `1` if input file is missing |
| `python vps.py route <from> <to> [--roads <file>]` | Compute shortest route and total distance using Dijkstra's algorithm | `0` if route found or disconnected (`No route from ...`), `1` if town unknown or file missing |

### Benchmark

Run the lookup timing comparison (`list`, `binary_search`, `set`):

```bash
python bench.py
```

## Running Tests

Run the automated test suite with:

```bash
python -m pytest -v
```

## GitHub Actions

Continuous integration is configured in `.github/workflows/tests.yml` to run `python -m pytest -v` on Python 3.12 on every `push` and `pull_request`.
