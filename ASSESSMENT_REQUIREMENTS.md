# ASSESSMENT_REQUIREMENTS.md

**Project:** Vaigai Parcel Service (VPS)  
**Assessment:** JRBA Section 2 – Software Programmer Practical Assessment  
**Register Number:** URK23AI1110  
**Source of Truth:** Official JRBA Section 2 Assessment Document (pending user upload/paste; checklist below tracks implemented items and items blocked on the official document).

---

## Pending Details Requiring the Official Assessment Document
- [ ] Supplied heavy parcel dataset for Task 1 `top_k_heaviest(..., 3)` validation (`["VPS1012", "VPS1003", "VPS1013"]`)
- [ ] Official Task 1 & Task 2 "Check Yourself" examples
- [ ] Exact printed output format for `vps.py route <from> <to>` when a route exists
- [ ] Exact starter `billing.py` code (with the 6 bugs) for mandatory commit `Add starter billing.py (with bugs)`
- [ ] Exact starter test code for `tests/test_vps.py`
- [ ] Student Name and College Code for Google Drive folder `JRBA_Programmer_<CollegeCode>_URK23AI1110_<YourName>`

---

## Task 1 – Algorithms and Complexity (`algorithms.py`, `COMPLEXITY.md`, `bench.py`) [20 Marks]
- [x] `binary_search(sorted_items, target)`: manual binary search, ascending unique list, return index or `-1`, handle empty list, no `sorted()`/`.sort()`/`.index()`
- [x] `merge_sort(items, key=None)`: manual stable merge sort, returns new list, does not mutate input, optional `key`, ascending, no `sorted()`/`.sort()`
- [x] `find_duplicates(ids)`: each duplicated ID once, ascending alphabetical order, uses set/dict, $O(n)$ detection excluding final sort
- [x] `top_k_heaviest(parcels, k)`: input list of `(parcel_id, weight_kg)`, returns `k` heaviest IDs (heaviest first, tie-break smaller `parcel_id` first), `k <= 0` -> `[]`, `k > len` -> all IDs, handles empty list
- [x] `build_graph(rows)`: input `(town_a, town_b, km)`, undirected weighted graph as `dict[str, dict[str, int/float]]`, both directions
- [x] `shortest_route(graph, start, end)`: Dijkstra using `heapq`, returns `(total_km, [start, ..., end])`, `(None, [])` if disconnected, `(0, [start])` if `start == end`, raises `ValueError("Unknown town: <name>")` if absent
- [x] `data/roads.csv`: exact 15-edge Tamil Nadu road dataset
- [x] `COMPLEXITY.md`: Markdown table (time, space, 1-line explanation) for `binary_search`, `merge_sort`, `find_duplicates`, `top_k_heaviest`, `shortest_route` (excluding `build_graph`)
- [x] `bench.py`: timing experiment for `n = 1_000, 10_000, 100_000, 1_000_000` with 500 random lookups comparing `x in list`, `binary_search`, `x in set` using `time.perf_counter()`, finishes < 1 min

## Task 2 – Object-Oriented Design (`models.py`) [20 Marks]
- [x] `InvalidStatusError(Exception)`
- [x] `Parcel(parcel_id, sender, destination, weight_kg)` with full validation, `BOOKED` initial status/history, `billable_kg()`, `advance()`, `mark_returned()`, `to_dict()`, `__repr__()`
- [x] `StandardParcel(Parcel)`: `service = "standard"`, `charge()` = `40 + 20 * billable_kg()`
- [x] `ExpressParcel(Parcel)`: `service = "express"`, `charge()` = `60 + 30 * billable_kg()`
- [x] `FragileParcel(StandardParcel)`: inherits `StandardParcel`, `service = "fragile"`, `charge()` = `super().charge() + 25`
- [x] `make_parcel(parcel_id, sender, destination, weight_kg, service)`: dict mapping, trim & case-insensitive, `ValueError(f"Unknown service: {service}")`
- [x] `Hub(name)`: dict indexed by `parcel_id`, `add()`, `find()`, `parcels_for()`, `count_by_status()`, `total_revenue()` (excluding `RETURNED`), `__len__()`, `__iter__()`
- [x] UML Class Diagram (`docs/class_diagram.drawio` + `docs/class_diagram.png`)

## Task 3 – Command-Line Application (`vps.py`) [15 Marks]
- [x] `data/bookings.csv`: exact 20-line dataset including empty line 8 and malformed rows
- [x] `load_bookings(path)` returning `(hub, rejected)` with accurate line numbers (`5, 9, 10, 12, 13, 18, 20`)
- [x] `main(argv=None)` with `summary`, `export`, and `route` commands verified against official outputs and exit codes

## Task 4 – Debugging and Testing (`billing.py`, `BUGS.md`, `tests/test_vps.py`) [20 Marks]
- [ ] Commit exact starter `billing.py` + starter tests with exact commit message: `Add starter billing.py (with bugs)`
- [ ] 6 separate `Fix:` commits, each with targeted test + single bug fix
- [ ] `BUGS.md` table (`# | Function | What goes wrong | Cause in code | Fix | How I found it`)
- [ ] `tests/test_vps.py`: starter tests + >= 15 meaningful tests covering all 4 modules, all passing via `python -m pytest -v`

## Task 5 – Git, GitHub Actions, Report, AI Log, Demo Video & Submission [25 Marks]
- [ ] `.github/workflows/tests.yml` matching official spec, green run on GitHub Actions
- [ ] `README.md` with setup, commands table (`Command | Purpose | Exit code`), tests, CI info
- [ ] `SP_URK23AI1110_Report.docx` (200–400 words excl. AI declaration, 6 exact headings, real screenshots + class diagram)
- [ ] `SP_URK23AI1110_AI_Log.xlsx` (`AI_Log` tab, >= 6 genuine entries + 3-line reflection)
- [ ] Demo video script & checklist (target 2m30s–2m55s)
- [ ] Manual Google Drive upload & sharing instructions (`Anyone with the link – Viewer`)
