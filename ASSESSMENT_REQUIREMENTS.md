# ASSESSMENT_REQUIREMENTS.md

**Project:** Vaigai Parcel Service (VPS)  
**Assessment:** JRBA Section 2 – Software Programmer Practical Assessment  
**Register Number:** URK23AI1110  
**Student Name / College Code:** `francisrubex` / `777`  
**Source of Truth:** Official JRBA Section 2 Assessment Document (17 pages, fully extracted and verified)

---

## Official Document Verification
- [x] Supplied heavy parcel dataset for Task 1 `top_k_heaviest(..., 3)` verified (`["VPS1012", "VPS1003", "VPS1013"]`)
- [x] All official Task 1 & Task 2 "Check Yourself" examples verified via `pytest`
- [x] Exact printed output format for `vps.py route <from> <to>` verified (`Tiruchirappalli -> Dindigul -> Madurai (165 km)`)
- [x] Exact starter `billing.py` code (with 6 bugs) committed with `Add starter billing.py (with bugs)`
- [x] Exact starter test code committed at top of `tests/test_vps.py`
- [x] Student Name and College Code recorded (`JRBA_Programmer_777_URK23AI1110_francisrubex`)

---

## Task 1 – Algorithms and Complexity (`algorithms.py`, `COMPLEXITY.md`, `bench.py`) [20 Marks]
- [x] `binary_search(sorted_items, target)`: manual binary search, ascending unique list, return index or `-1`, handle empty list, no `sorted()`/`.sort()`/`.index()`
- [x] `merge_sort(items, key=None)`: manual stable merge sort, returns new list, does not mutate input, optional `key`, ascending, no `sorted()`/`.sort()`
- [x] `find_duplicates(ids)`: each duplicated ID once, ascending alphabetical order, uses set/dict, $O(n)$ detection excluding final sort
- [x] `top_k_heaviest(parcels, k)`: returns `k` heaviest IDs (heaviest first, tie-break smaller `parcel_id`), handles `k <= 0`, `k > len`, and empty list
- [x] `build_graph(rows)`: undirected weighted graph as `dict[str, dict[str, int]]`, both directions
- [x] `shortest_route(graph, start, end)`: Dijkstra using `heapq`, `(total_km, path)`, `(None, [])` if disconnected, `(0, [start])` if `start == end`, `ValueError("Unknown town: <name>")`
- [x] `data/roads.csv`: exact 15-edge Tamil Nadu road dataset
- [x] `COMPLEXITY.md`: Markdown table (time, space, 1-line explanation) for the 5 algorithm functions (excluding `build_graph`)
- [x] `bench.py`: timing experiment for `n = 1,000` to `1,000,000` with 500 lookups (`list`, `binary_search`, `set`), screenshot saved in `docs/bench_output.png`

## Task 2 – Object-Oriented Design (`models.py`) [20 Marks]
- [x] `InvalidStatusError(Exception)`
- [x] `Parcel(parcel_id, sender, destination, weight_kg)` validation, `BOOKED` initial status/history, `billable_kg()`, `advance()`, `mark_returned()`, `to_dict()`, `__repr__()`
- [x] `StandardParcel`, `ExpressParcel`, `FragileParcel` (inherits `StandardParcel`, uses `super().charge() + 25`)
- [x] `make_parcel(...)` dict dispatch, trim & case-insensitive, `ValueError("Unknown service: <name>")`
- [x] `Hub(name)` with `add`, `find`, `parcels_for`, `count_by_status`, `total_revenue`, `__len__`, `__iter__`
- [x] UML Class Diagram (`docs/class_diagram.drawio` + `docs/class_diagram.png`)

## Task 3 – Command-Line Application (`vps.py`) [15 Marks]
- [x] `data/bookings.csv`: exact 20-line dataset including empty line 8 and malformed rows
- [x] `load_bookings(path)` returning `(hub, rejected)` with exact rejected lines `[5, 9, 10, 12, 13, 18, 20]`
- [x] `main(argv=None)` with `summary`, `export`, and `route` commands verified against all official Check Yourself examples

## Task 4 – Debugging and Testing (`billing.py`, `BUGS.md`, `tests/test_vps.py`) [20 Marks]
- [x] Exact starter `billing.py` committed with `Add starter billing.py (with bugs)` (`f722554`)
- [x] Exact starter tests committed (`0b44eee`)
- [x] 6 separate `Fix:` commits (`6bc7eb0`, `babef64`, `61815f8`, `f75d688`, `0eabdfb`, `bb4985d`), each verified failing before fix and passing after fix
- [x] `BUGS.md` completed for all 6 bugs
- [x] `tests/test_vps.py`: 19 passing tests covering all 4 modules using `pytest.raises`, `tmp_path`, `capsys`

## Task 5 – Git, GitHub Actions, Report, AI Log, Demo Video & Submission [25 Marks]
- [x] `.github/workflows/tests.yml` matching official spec
- [x] `README.md` with setup, commands table (`Command | Purpose | Exit code`), tests, CI info
- [x] `drive_upload/SP_URK23AI1110_Report.docx` generated (318 words excl. AI declaration, all 6 headings, real `bench.py` screenshot + class diagram; pending green Actions screenshot after push)
- [x] `drive_upload/SP_URK23AI1110_AI_Log.xlsx` generated (`AI_Log` tab, 6 entries covering Tasks 1–4, 3-line reflection)
- [x] `drive_upload/DEMO_SCRIPT.md` prepared (2m40s script covering all 8 steps)
- [ ] Push commits to GitHub (awaiting user approval / auth) and verify green Actions run + add Actions screenshot to Report
- [ ] Record `SP_URK23AI1110_Demo.mp4`, upload 3 files to Drive folder `JRBA_Programmer_777_URK23AI1110_francisrubex`, set `Anyone with the link – Viewer`, and submit Google Form
