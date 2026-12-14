# AGENT_PROGRESS.md

## Current Phase
Tasks 1, 2, and 3 implemented and verified locally. Blocked on Task 4 until the official JRBA Section 2 assessment document is provided.

## Completed Work
- Environment: Created `.venv` with Python 3.13.5 and installed `pytest 9.2.0`.
- Datasets: Created `data/roads.csv` (15 edges) and `data/bookings.csv` (20 lines with line 8 blank).
- Task 1: Implemented all 6 functions in `algorithms.py`, wrote `COMPLEXITY.md`, wrote and ran `bench.py`.
- Task 2: Implemented `InvalidStatusError`, `Parcel`, `StandardParcel`, `ExpressParcel`, `FragileParcel`, `make_parcel`, and `Hub` in `models.py`; created editable UML diagram `docs/class_diagram.drawio` and rendered `docs/class_diagram.png`.
- Task 3: Implemented `load_bookings` and `main` (`summary`, `export`, `route`) in `vps.py`.

## Files Created or Modified
- `requirements.txt`, `.gitignore`, `ASSESSMENT_REQUIREMENTS.md`, `AGENT_PROGRESS.md`
- `data/roads.csv`, `data/bookings.csv`
- `algorithms.py`, `COMPLEXITY.md`, `bench.py`
- `models.py`, `docs/class_diagram.drawio`, `docs/class_diagram.png`
- `vps.py`

## Tests & Checks Executed
- Task 1 checks: Verified `binary_search`, `merge_sort` (stability & non-mutation), `find_duplicates`, `top_k_heaviest`, `build_graph`, and `shortest_route` (`165 km` Tiruchirappalli -> Madurai, `(None, [])` to Rameswaram).
- `bench.py`: Completed all 4 sizes (`1,000` to `1,000,000`) in ~2s total (`list`: `1.754543s`, `binary_search`: `0.001801s`, `set`: `0.000127s` at `n=1,000,000`).
- Task 2 checks: Verified `billable_kg`, pricing formulas, `FragileParcel` inheritance, status transitions, `InvalidStatusError`, and `Hub` methods including `RETURNED` revenue exclusion.
- Task 3 checks:
  - `python vps.py summary data/bookings.csv` -> `Valid bookings: 11`, `Rejected rows: 7`, `Total charge: Rs 2085`, `By service: express=4, fragile=3, standard=4` (exit `0`), rejected lines `[5, 9, 10, 12, 13, 18, 20]`.
  - `python vps.py export data/bookings.csv out/report.json` -> `Wrote out/report.json (11 parcels)` (exit `0`).
  - `python vps.py route Tiruchirappalli Madurai` -> `Tiruchirappalli -> Dindigul -> Madurai (165 km)` (exit `0`).
  - `python vps.py route Tiruchirappalli Rameswaram` -> `No route from Tiruchirappalli to Rameswaram` (exit `0`).
  - `python vps.py route Trichy Madurai` -> `Error: Unknown town: Trichy` on stderr (exit `1`).
  - `python vps.py route Tiruchirappalli Madurai --roads missing.csv` -> `Error: file not found: missing.csv` on stderr (exit `1`).

## Remaining Tasks
- **Blocked on Official Document:** Obtain exact starter `billing.py` (with 6 bugs) and starter tests, commit `Add starter billing.py (with bugs)`, fix each bug across 6 `Fix:` commits, write `BUGS.md`, and complete `tests/test_vps.py`.
- Cross-check Task 1 `top_k_heaviest` heavy parcel dataset and Task 1/2/3 Check Yourself examples against the official document.
- Add `.github/workflows/tests.yml` and `README.md`.
- Generate `SP_URK23AI1110_Report.docx`, `SP_URK23AI1110_AI_Log.xlsx`, and Demo Video script locally for manual upload.
- Push to GitHub after your approval and verify GitHub Actions green run.

## Decisions / Inputs Needed from User
1. **Official JRBA Section 2 Assessment Document** (needed for Task 4 starter `billing.py` and starter tests, plus Task 1–3 Check Yourself verification).
2. **Your Name and College Code** for `JRBA_Programmer_<CollegeCode>_URK23AI1110_<YourName>` and the local Report / AI Log files.
