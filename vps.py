"""Command-line application for Vaigai Parcel Service (VPS)."""

import argparse
import csv
import json
from pathlib import Path
import sys

from algorithms import build_graph, shortest_route
from models import Hub, make_parcel


# AI-assisted (Gemini), reviewed and tested by me.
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


def _cmd_summary(bookings_path):
    """Print booking counts, total charge, and service breakdown."""
    try:
        hub, rejected = load_bookings(bookings_path)
    except OSError:
        print(f"Error: file not found: {bookings_path}", file=sys.stderr)
        return 1

    service_counts = {}
    for parcel in hub:
        service_counts[parcel.service] = service_counts.get(parcel.service, 0) + 1

    breakdown = ", ".join(
        f"{service}={count}" for service, count in sorted(service_counts.items())
    )
    print(f"Valid bookings: {len(hub)}")
    print(f"Rejected rows: {len(rejected)}")
    print(f"Total charge: Rs {hub.total_revenue()}")
    print(f"By service: {breakdown}")
    return 0


def _cmd_export(bookings_path, output_path):
    """Export valid parcels and rejected rows to a JSON report file."""
    try:
        hub, rejected = load_bookings(bookings_path)
    except OSError:
        print(f"Error: file not found: {bookings_path}", file=sys.stderr)
        return 1

    target = Path(output_path)
    target.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "valid_count": len(hub),
        "rejected": rejected,
        "total_charge": hub.total_revenue(),
        "parcels": [parcel.to_dict() for parcel in hub],
    }
    with open(target, mode="w", encoding="utf-8") as handle:
        json.dump(payload, handle, indent=2)

    print(f"Wrote {output_path} ({len(hub)} parcels)")
    return 0


def _load_roads(roads_path):
    """Read (from, to, km) tuples from a roads CSV file."""
    rows = []
    with open(roads_path, mode="r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        for row in reader:
            km_text = row["km"].strip()
            try:
                km = int(km_text)
            except ValueError:
                km = float(km_text)
            rows.append((row["from"].strip(), row["to"].strip(), km))
    return rows


def _cmd_route(origin, destination, roads_path):
    """Find and print the shortest route between two towns."""
    try:
        rows = _load_roads(roads_path)
    except OSError:
        print(f"Error: file not found: {roads_path}", file=sys.stderr)
        return 1

    graph = build_graph(rows)
    try:
        total_km, path = shortest_route(graph, origin, destination)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    if total_km is None:
        print(f"No route from {origin} to {destination}")
        return 0

    print(f"{' -> '.join(path)} ({total_km} km)")
    return 0


def build_parser():
    """Create the CLI argument parser."""
    parser = argparse.ArgumentParser(
        prog="vps.py",
        description="Vaigai Parcel Service (VPS) management CLI",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    summary_parser = subparsers.add_parser(
        "summary", help="Print a summary of CSV parcel bookings"
    )
    summary_parser.add_argument("bookings", help="Path to bookings CSV file")

    export_parser = subparsers.add_parser(
        "export", help="Export valid bookings and rejections to JSON"
    )
    export_parser.add_argument("bookings", help="Path to bookings CSV file")
    export_parser.add_argument("output", help="Path to output JSON file")

    route_parser = subparsers.add_parser(
        "route", help="Find shortest route between two towns"
    )
    route_parser.add_argument("origin", help="Starting town")
    route_parser.add_argument("destination", help="Destination town")
    route_parser.add_argument(
        "--roads",
        default="data/roads.csv",
        help="Path to roads CSV file (default: data/roads.csv)",
    )

    return parser


def main(argv=None):
    """CLI entry point returning an integer exit code."""
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "summary":
        return _cmd_summary(args.bookings)
    if args.command == "export":
        return _cmd_export(args.bookings, args.output)
    if args.command == "route":
        return _cmd_route(args.origin, args.destination, args.roads)

    return 1


if __name__ == "__main__":
    sys.exit(main())
