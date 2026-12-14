# AGENT_PROGRESS.md

## Current Phase
Local development, debugging, automated testing, and local submission artifacts complete. Ready for GitHub push, GitHub Actions verification, Demo Video recording, and manual Google Drive upload.

## Completed Work
- **Task 1:** Implemented all 6 functions in `algorithms.py`, wrote `COMPLEXITY.md`, created and ran `bench.py`, and captured real terminal screenshot (`docs/bench_output.png`).
- **Task 2:** Implemented `InvalidStatusError`, `Parcel`, `StandardParcel`, `ExpressParcel`, `FragileParcel`, `make_parcel`, and `Hub` in `models.py`; created UML class diagram (`docs/class_diagram.drawio`, `docs/class_diagram.png`).
- **Task 3:** Implemented `load_bookings` and `main` (`summary`, `export`, `route`) in `vps.py`; verified all Check Yourself outputs and exit codes.
- **Task 4:** Committed exact starter `billing.py` (`Add starter billing.py (with bugs)`) and starter tests (`Add starter tests`); isolated and fixed all 6 billing bugs across 6 separate `Fix:` commits; added comprehensive tests (`tests/test_vps.py`, 19 tests); created `BUGS.md` and `.github/workflows/tests.yml`.
- **Task 5 / Docs:** Created `README.md`, `drive_upload/SP_URK23AI1110_Report.docx` (318 words excl. AI declaration), `drive_upload/SP_URK23AI1110_AI_Log.xlsx` (`AI_Log` tab, 6 entries + 3-line reflection), and `drive_upload/DEMO_SCRIPT.md`.

## Files Created or Modified
- Repo files: `algorithms.py`, `COMPLEXITY.md`, `bench.py`, `models.py`, `vps.py`, `billing.py`, `BUGS.md`, `README.md`, `requirements.txt`, `.gitignore`, `ASSESSMENT_REQUIREMENTS.md`, `AGENT_PROGRESS.md`, `data/roads.csv`, `data/bookings.csv`, `tests/test_vps.py`, `.github/workflows/tests.yml`, `docs/class_diagram.drawio`, `docs/class_diagram.png`, `docs/bench_output.png`.
- Local Drive-upload files (excluded from Git via `.git/info/exclude`): `drive_upload/SP_URK23AI1110_Report.docx`, `drive_upload/SP_URK23AI1110_AI_Log.xlsx`, `drive_upload/DEMO_SCRIPT.md`.

## Tests Executed & Actual Results
- `.\.venv\Scripts\python.exe -m pytest -v`: **19 passed in 0.12s** (0 failed, 0 skipped).
- `.\.venv\Scripts\python.exe bench.py`: finished in ~2s (`n=1,000,000`: `list` `1.777187s`, `binary_search` `0.001718s`, `set` `0.000133s`).
- CLI verification (`vps.py`): `summary` (`11` valid, `7` rejected, `Rs 2085`, `express=4, fragile=3, standard=4`), `export` (`Wrote out/report.json (11 parcels)`), `route` (`165 km`, `No route from Tiruchirappalli to Rameswaram` exit 0, `Unknown town: Trichy` exit 1, `file not found: missing.csv` exit 1).

## Remaining Tasks (Manual / Approval Required)
1. Push local `main` branch (`git push -u origin main`) to GitHub and verify the repository is public and GitHub Actions passes green.
2. Take a screenshot of the passing GitHub Actions run and paste it under Heading 4 (`4. Bug Fix Summary`) of `SP_URK23AI1110_Report.docx` (or convert to Google Doc in Drive and paste it there).
3. Record the demo video (`SP_URK23AI1110_Demo.mp4`, under 3 minutes) following `drive_upload/DEMO_SCRIPT.md`.
4. Upload the 3 files to Google Drive folder `JRBA_Programmer_777_URK23AI1110_francisrubex` with sharing set to **Anyone with the link – Viewer**, then submit the college Google Form.
