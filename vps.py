"""Command-line application for Vaigai Parcel Service (VPS)."""

import csv

from models import Hub, make_parcel


def load_bookings(path):
    """Load parcel bookings from a CSV file into a Hub, collecting rejected rows."""
    hub = Hub("Vaigai Hub")
    rejected = []

    with open(path, mode="r", encoding="utf-8", newline="") as handle:
        for line_no, raw_line in enumerate(handle, start=1):
            if line_no == 1:
                continue
            if not raw_line.strip():
                continue

            row = next(csv.reader([raw_line]))
            fields = [cell.strip() for cell in row]
            if len(fields) != 5:
                rejected.append(
                    {
                        "line": line_no,
                        "reason": f"Expected 5 columns, got {len(fields)}",
                    }
                )
                continue

            parcel_id, sender, destination, weight_text, service = fields
            try:
                try:
                    weight_kg = int(weight_text)
                except ValueError:
                    weight_kg = float(weight_text)
                parcel = make_parcel(parcel_id, sender, destination, weight_kg, service)
                hub.add(parcel)
            except ValueError as exc:
                rejected.append({"line": line_no, "reason": str(exc)})

    return hub, rejected
