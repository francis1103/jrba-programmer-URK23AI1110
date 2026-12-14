# ASSESSMENT_REQUIREMENTS.md

**Project:** Vaigai Parcel Service (VPS)  
**Assessment:** JRBA Section 2 – Software Programmer Practical Assessment  
**Register Number:** URK23AI1110  
**Source of Truth:** Official JRBA Section 2 Assessment Document (pending local upload/inspection; checklist below reflects all specifications confirmed so far, with missing document-specific details explicitly flagged).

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
- [ ] `binary_search(sorted_items, target)`: manual binary search, ascending unique list, return index or `-1`, handle empty list, no `sorted()`/`.sort()`/`.index()`
- [ ] `merge_sort(items, key=None)`: manual stable merge sort, returns new list, does not mutate input, optional `key`, ascending, no `sorted()`/`.sort()`
- [ ] `find_duplicates(ids)`: each duplicated ID once, ascending alphabetical order, uses set/dict, $O(n)$ detection excluding final sort
- [ ] `top_k_heaviest(parcels, k)`: input list of `(parcel_id, weight_kg)`, returns `k` heaviest IDs (heaviest first, tie-break smaller `parcel_id` first), `k <= 0` -> `[]`, `k > len` -> all IDs, handles empty list
- [ ] `build_graph(rows)`: input `(town_a, town_b, km)`, undirected weighted graph as `dict[str, dict[str, int/float]]`, both directions
- [ ] `shortest_route(graph, start, end)`: Dijkstra using `heapq`, returns `(total_km, [start, ..., end])`, `(None, [])` if disconnected, `(0, [start])` if `start == end`, raises `ValueError("Unknown town: <name>")` if absent
- [ ] `data/roads.csv`: exact 15-edge Tamil Nadu road dataset
- [ ] `COMPLEXITY.md`: Markdown table (time, space, 1-line explanation) for `binary_search`, `merge_sort`, `find_duplicates`, `top_k_heaviest`, `shortest_route` (excluding `build_graph`)
- [ ] `bench.py`: timing experiment for `n = 1_000, 10_000, 100_000, 1_000_000` with 500 random lookups comparing `x in list`, `binary_search`, `x in set` using `time.perf_counter()`, finishes < 1 min

## Task 2 – Object-Oriented Design (`models.py`) [20 Marks]
- [ ] `InvalidStatusError(Exception)`
- [ ] `Parcel(parcel_id, sender, destination, weight_kg)`:
  - [ ] `parcel_id` starts with `VPS` + 4 digits
  - [ ] `sender` and `destination` non-empty after `.strip()`
  - [ ] `weight_kg` is `int` or `float` (reject `bool`, numeric strings), `0 < weight_kg <= 30`
  - [ ] Initial `status = "BOOKED"`, `history = ["BOOKED"]`
  - [ ] `billable_kg()` rounds upward to next whole kg, minimum 1
  - [ ] Status methods: `advance()` (`BOOKED -> IN_TRANSIT -> OUT_FOR_DELIVERY -> DELIVERED`), `mark_returned()` (only from `IN_TRANSIT` or `OUT_FOR_DELIVERY`), invalid transitions raise `InvalidStatusError`, valid transitions append to `history`
  - [ ] `to_dict()` returning `parcel_id`, `sender`, `destination`, `service`, `weight_kg`, `charge`
  - [ ] Readable `__repr__`
- [ ] `StandardParcel(Parcel)`: `service = "standard"`, `charge()` = `40 + 20 * billable_kg()`
- [ ] `ExpressParcel(Parcel)`: `service = "express"`, `charge()` = `60 + 30 * billable_kg()`
- [ ] `FragileParcel(StandardParcel)`: inherits `StandardParcel`, `service = "fragile"`, `charge()` = `super().charge() + 25`
- [ ] `make_parcel(parcel_id, sender, destination, weight_kg, service)`: dict mapping, trim & case-insensitive, `ValueError(f"Unknown service: {service}")`
- [ ] `Hub(name)`: dict indexed by `parcel_id`, `add(parcel)` (raises `ValueError("Duplicate parcel id: <id>")`), `find(parcel_id)`, `parcels_for(destination)` (insertion order), `count_by_status()`, `total_revenue()` (excludes `RETURNED`), `__len__()`, `__iter__()`
- [ ] UML Class Diagram (editable source + exported image)

## Task 3 – Command-Line Application (`vps.py`) [15 Marks]
- [ ] `data/bookings.csv`: exact 20-line dataset including empty line and malformed rows
- [ ] `load_bookings(path)` returning `(hub, rejected)` using `csv`, line 1 header, skips empty lines accurately without shifting line numbers, strips whitespace, requires 5 fields, catches `ValueError` via `make_parcel()` and `Hub.add()`
- [ ] `main(argv=None)` returning exit code:
  - [ ] `python vps.py summary data/bookings.csv` -> 4 exact lines (`Valid bookings: 11`, `Rejected rows: 7`, `Total charge: Rs 2085`, `By service: express=4, fragile=3, standard=4`; rejected lines `5, 9, 10, 12, 13, 18, 20`)
  - [ ] `python vps.py export data/bookings.csv out/report.json` -> creates dir, writes JSON (`valid_count`, `rejected`, `total_charge`, `parcels`), prints `Wrote out/report.json (11 parcels)`
  - [ ] `python vps.py route <from> <to> [--roads <file>]` -> default `data/roads.csv`, prints route & distance or `No route from <from> to <to>` (exit 0); unknown town or missing file prints `Error: ...` to `stderr` (exit 1), no tracebacks

## Task 4 – Debugging and Testing (`billing.py`, `BUGS.md`, `tests/test_vps.py`) [20 Marks]
- [ ] Commit exact starter `billing.py` + starter tests with exact commit message: `Add starter billing.py (with bugs)`
- [ ] 6 separate `Fix:` commits, each with targeted test + single bug fix
- [ ] `BUGS.md` table (`# | Function | What goes wrong | Cause in code | Fix | How I found it`)
- [ ] `tests/test_vps.py`: starter tests + >= 15 meaningful tests covering all 4 modules, all passing via `python -m pytest -v`

## Task 5 – Git, GitHub Actions, Report, AI Log, Demo Video & Submission [25 Marks]
- [ ] `.github/workflows/tests.yml` matching official spec, green run on GitHub Actions
- [ ] `README.md` with setup, commands table (`Command | Purpose | Exit code`), tests, CI info
- [ ] `SP_URK23AI1110_Report.docx` (200–400 words excl. AI declaration, 6 exact headings, real screenshots + class diagram)
- [ ] `SP_URK23AI1110_AI_Log` (spreadsheet with `AI_Log` tab, >= 6 genuine entries + 3-line reflection)
- [ ] Demo video script & checklist (target 2m30s–2m55s)
- [ ] Manual Google Drive upload & sharing instructions (`Anyone with the link – Viewer`)
