import csv
import json
import pytest
import algorithms
import billing
import models
import vps


def test_binary_search_finds_item():
    assert algorithms.binary_search([3, 8, 15, 21], 15) == 2


def test_standard_parcel_charge():
    p = models.make_parcel("VPS1001", "Sri Ganesh Stores", "Madurai", 2.5, "standard")
    assert p.charge() == 100


def test_round_up_kg_rounds_up():
    assert billing.round_up_kg(2.3) == 3


def test_summary_command(capsys):
    assert vps.main(["summary", "data/bookings.csv"]) == 0
    assert "Valid bookings: 11" in capsys.readouterr().out


# ---- my own tests below ----


def test_round_up_kg_minimum_and_exact():
    assert billing.round_up_kg(2.3) == 3
    assert billing.round_up_kg(0.2) == 1
    assert billing.round_up_kg(4) == 4


def test_chargeable_weight_uses_higher():
    assert billing.chargeable_weight(2, 40, 30, 20) == 5
    assert billing.chargeable_weight(7.2, 10, 10, 10) == 8


def test_parse_amount_handles_commas_and_spaces():
    assert billing.parse_amount("Rs 1,250") == 1250
    assert billing.parse_amount(" 980 ") == 980


def test_discount_percent_inclusive_slabs():
    assert billing.discount_percent(4999) == 0
    assert billing.discount_percent(5000) == 5
    assert billing.discount_percent(19999) == 5
    assert billing.discount_percent(20000) == 10


def test_add_line_independent_default_list():
    first = billing.add_line("Parcel VPS1001", 100)
    second = billing.add_line("Parcel VPS1002", 90)
    assert first == [{"description": "Parcel VPS1001", "amount": 100}]
    assert second == [{"description": "Parcel VPS1002", "amount": 90}]


def test_invoice_total_includes_all_lines():
    assert billing.invoice_total([{"amount": 3000}, {"amount": 2500}]) == {
        "subtotal": 5500,
        "discount": 275,
        "gst": 940,
        "total": 6165,
    }
    assert billing.invoice_total([{"amount": 4000}])["total"] == 4720
    assert billing.invoice_total([]) == {
        "subtotal": 0,
        "discount": 0,
        "gst": 0,
        "total": 0,
    }


def test_binary_search_edges():
    items = [3, 8, 15, 21, 34, 55]
    assert algorithms.binary_search(items, 21) == 3
    assert algorithms.binary_search(items, 4) == -1
    assert algorithms.binary_search([], 5) == -1


def test_merge_sort_stability_and_non_mutation():
    nums = [42, 7, 19, 7, 3, 25]
    assert algorithms.merge_sort(nums) == [3, 7, 7, 19, 25, 42]
    assert nums == [42, 7, 19, 7, 3, 25]

    rows = [
        ("VPS1003", "Karur"),
        ("VPS1001", "Madurai"),
        ("VPS1002", "Thanjavur"),
        ("VPS1011", "Madurai"),
        ("VPS1005", "Kumbakonam"),
    ]
    sorted_rows = algorithms.merge_sort(rows, key=lambda r: r[1])
    assert [r[0] for r in sorted_rows] == [
        "VPS1003",
        "VPS1005",
        "VPS1001",
        "VPS1011",
        "VPS1002",
    ]


def test_find_duplicates_and_top_k_heaviest():
    dups = algorithms.find_duplicates(
        ["VPS1002", "VPS1005", "VPS1002", "VPS1009", "VPS1005", "VPS1002", "VPS1001"]
    )
    assert dups == ["VPS1002", "VPS1005"]

    parcels = [
        ("VPS1001", 2.5),
        ("VPS1002", 0.8),
        ("VPS1003", 12),
        ("VPS1005", 4.2),
        ("VPS1008", 6.75),
        ("VPS1011", 9.1),
        ("VPS1012", 18.4),
        ("VPS1014", 2),
        ("VPS1016", 5),
        ("VPS1013", 12),
    ]
    assert algorithms.top_k_heaviest(parcels, 3) == ["VPS1012", "VPS1003", "VPS1013"]
    assert algorithms.top_k_heaviest(parcels, 0) == []
    assert algorithms.top_k_heaviest([], 3) == []
    assert len(algorithms.top_k_heaviest(parcels, 50)) == len(parcels)


def test_build_graph_and_shortest_route():
    with open("data/roads.csv", encoding="utf-8", newline="") as handle:
        rows = [
            (r["from"], r["to"], int(r["km"]))
            for r in csv.DictReader(handle)
        ]
    graph = algorithms.build_graph(rows)
    assert graph["Tiruchirappalli"]["Thanjavur"] == 58
    assert graph["Thanjavur"]["Tiruchirappalli"] == 58

    assert algorithms.shortest_route(graph, "Tiruchirappalli", "Madurai") == (
        165,
        ["Tiruchirappalli", "Dindigul", "Madurai"],
    )
    assert algorithms.shortest_route(graph, "Tiruchirappalli", "Kumbakonam") == (
        98,
        ["Tiruchirappalli", "Thanjavur", "Kumbakonam"],
    )
    assert algorithms.shortest_route(graph, "Karur", "Kumbakonam") == (
        178,
        ["Karur", "Tiruchirappalli", "Thanjavur", "Kumbakonam"],
    )
    assert algorithms.shortest_route(graph, "Madurai", "Ariyalur") == (
        260,
        ["Madurai", "Dindigul", "Tiruchirappalli", "Perambalur", "Ariyalur"],
    )
    assert algorithms.shortest_route(graph, "Tiruchirappalli", "Rameswaram") == (None, [])
    assert algorithms.shortest_route(graph, "Madurai", "Madurai") == (0, ["Madurai"])
    with pytest.raises(ValueError, match="Unknown town: Trichy"):
        algorithms.shortest_route(graph, "Trichy", "Madurai")


def test_parcel_subclasses_inheritance_and_validation():
    p1 = models.make_parcel("VPS1001", "Sri Ganesh Stores", "Madurai", 2.5, "standard")
    p2 = models.make_parcel("VPS1002", "Kaveri Textiles", "Thanjavur", 0.8, "Express")
    p3 = models.make_parcel("VPS1003", "Arul Pharma", "Karur", 12, "fragile")

    assert p1.charge() == 100
    assert p2.charge() == 90
    assert p3.charge() == 305
    assert isinstance(p3, models.FragileParcel)
    assert isinstance(p3, models.StandardParcel)
    assert models.StandardParcel("VPS1001", "A", "B", 30).charge() == 640

    bad_inputs = [
        ("VPS12", "A", "B", 2),
        ("VPS1001", "   ", "B", 2),
        ("VPS1001", "A", "", 2),
        ("VPS1001", "A", "B", 0),
        ("VPS1001", "A", "B", 30.5),
        ("VPS1001", "A", "B", -2),
        ("VPS1001", "A", "B", True),
        ("VPS1001", "A", "B", "5"),
    ]
    for args in bad_inputs:
        with pytest.raises(ValueError):
            models.StandardParcel(*args)

    with pytest.raises(ValueError, match="Unknown service: overnight"):
        models.make_parcel("VPS1009", "Arul Pharma", "Ariyalur", 3, "overnight")


def test_parcel_status_transitions_and_history():
    p = models.make_parcel("VPS1001", "Sri Ganesh Stores", "Madurai", 2.5, "standard")
    with pytest.raises(models.InvalidStatusError):
        p.mark_returned()

    p.advance()
    p.advance()
    p.advance()
    assert p.history == ["BOOKED", "IN_TRANSIT", "OUT_FOR_DELIVERY", "DELIVERED"]
    with pytest.raises(models.InvalidStatusError):
        p.advance()


def test_hub_operations_and_returned_revenue():
    hub = models.Hub("Tiruchirappalli")
    p1 = models.make_parcel("VPS1001", "Sri Ganesh Stores", "Madurai", 2.5, "standard")
    p2 = models.make_parcel("VPS1002", "Kaveri Textiles", "Thanjavur", 0.8, "Express")
    p3 = models.make_parcel("VPS1003", "Arul Pharma", "Karur", 12, "fragile")

    for parcel in (p1, p2, p3):
        hub.add(parcel)

    assert len(hub) == 3
    assert hub.total_revenue() == 495
    assert hub.find("VPS9999") is None
    assert hub.parcels_for("Madurai") == [p1]

    with pytest.raises(ValueError, match="Duplicate parcel id: VPS1002"):
        hub.add(models.make_parcel("VPS1002", "Dup", "Thanjavur", 1, "standard"))

    hub.find("VPS1002").advance()
    hub.find("VPS1002").mark_returned()
    assert hub.total_revenue() == 405
    assert hub.count_by_status() == {"BOOKED": 2, "RETURNED": 1}


# AI-assisted (Gemini), reviewed and tested by me.
def test_load_bookings_and_export_command(tmp_path, capsys):
    hub, rejected = vps.load_bookings("data/bookings.csv")
    assert len(hub) == 11
    assert len(rejected) == 7
    assert [row["line"] for row in rejected] == [5, 9, 10, 12, 13, 18, 20]
    assert hub.find("VPS1003").sender == "Arul Pharma"

    out_file = tmp_path / "nested" / "report.json"
    assert vps.main(["export", "data/bookings.csv", str(out_file)]) == 0
    stdout = capsys.readouterr().out
    assert f"Wrote {out_file} (11 parcels)" in stdout

    data = json.loads(out_file.read_text(encoding="utf-8"))
    assert data["valid_count"] == 11
    assert data["total_charge"] == 2085
    assert len(data["rejected"]) == 7
    assert data["parcels"][0]["parcel_id"] == "VPS1001"
    assert data["parcels"][0]["charge"] == 100


def test_route_command_and_error_handling(capsys):
    assert vps.main(["route", "Tiruchirappalli", "Madurai"]) == 0
    assert "Tiruchirappalli -> Dindigul -> Madurai (165 km)" in capsys.readouterr().out

    assert vps.main(["route", "Tiruchirappalli", "Rameswaram"]) == 0
    assert "No route from Tiruchirappalli to Rameswaram" in capsys.readouterr().out

    assert vps.main(["route", "Trichy", "Madurai"]) == 1
    assert "Error: Unknown town: Trichy" in capsys.readouterr().err

    assert vps.main(["summary", "missing.csv"]) == 1
    assert "Error: file not found: missing.csv" in capsys.readouterr().err

