"""Object-oriented domain models for Vaigai Parcel Service (VPS)."""

import math


class InvalidStatusError(Exception):
    """Raised when an invalid parcel status transition is attempted."""


class Parcel:
    """Base parcel entity with validation, billable weight, and serialization."""

    service = "parcel"
    _NEXT_STATUS = {
        "BOOKED": "IN_TRANSIT",
        "IN_TRANSIT": "OUT_FOR_DELIVERY",
        "OUT_FOR_DELIVERY": "DELIVERED",
    }
    _RETURNABLE_STATUSES = {"IN_TRANSIT", "OUT_FOR_DELIVERY"}

    def __init__(self, parcel_id, sender, destination, weight_kg):
        if (
            not isinstance(parcel_id, str)
            or len(parcel_id) != 7
            or not parcel_id.startswith("VPS")
            or not (parcel_id[3:].isascii() and parcel_id[3:].isdigit())
        ):
            raise ValueError(
                f"Invalid parcel_id {parcel_id!r}: must start with 'VPS' followed by 4 digits"
            )

        if not isinstance(sender, str) or not sender.strip():
            raise ValueError("Sender must be a non-empty string")

        if not isinstance(destination, str) or not destination.strip():
            raise ValueError("Destination must be a non-empty string")

        if (
            isinstance(weight_kg, bool)
            or not isinstance(weight_kg, (int, float))
            or math.isnan(weight_kg)
            or math.isinf(weight_kg)
        ):
            raise ValueError(f"Invalid weight_kg {weight_kg!r}: must be an int or float")

        if weight_kg <= 0 or weight_kg > 30:
            raise ValueError(
                f"Invalid weight_kg {weight_kg!r}: must be > 0 and <= 30 kg"
            )

        self.parcel_id = parcel_id
        self.sender = sender.strip()
        self.destination = destination.strip()
        self.weight_kg = weight_kg
        self.status = "BOOKED"
        self.history = ["BOOKED"]

    def billable_kg(self):
        """Return weight rounded upward to the next whole kg, minimum 1."""
        return max(1, math.ceil(self.weight_kg))

    def advance(self):
        """Advance parcel to the next delivery stage or raise InvalidStatusError."""
        next_status = self._NEXT_STATUS.get(self.status)
        if next_status is None:
            raise InvalidStatusError(f"Cannot advance parcel from status {self.status}")
        self.status = next_status
        self.history.append(self.status)
        return self.status

    def mark_returned(self):
        """Mark parcel as RETURNED when in transit or out for delivery."""
        if self.status not in self._RETURNABLE_STATUSES:
            raise InvalidStatusError(f"Cannot return parcel from status {self.status}")
        self.status = "RETURNED"
        self.history.append(self.status)
        return self.status

    def charge(self):
        """Return the delivery charge for this parcel."""
        raise NotImplementedError("Subclasses must implement charge()")

    def to_dict(self):
        """Return a JSON-serializable dictionary representation of the parcel."""
        return {
            "parcel_id": self.parcel_id,
            "sender": self.sender,
            "destination": self.destination,
            "service": self.service,
            "weight_kg": self.weight_kg,
            "charge": self.charge(),
        }

    def __repr__(self):
        return (
            f"{type(self).__name__}(parcel_id={self.parcel_id!r}, "
            f"sender={self.sender!r}, destination={self.destination!r}, "
            f"weight_kg={self.weight_kg!r}, status={self.status!r})"
        )


class StandardParcel(Parcel):
    """Standard parcel service: Rs 40 base + Rs 20 per billable kg."""

    service = "standard"

    def charge(self):
        return 40 + 20 * self.billable_kg()


class ExpressParcel(Parcel):
    """Express parcel service: Rs 60 base + Rs 30 per billable kg."""

    service = "express"

    def charge(self):
        return 60 + 30 * self.billable_kg()


class FragileParcel(StandardParcel):
    """Fragile parcel service: StandardParcel charge plus Rs 25 handling fee."""

    service = "fragile"

    def charge(self):
        return super().charge() + 25


SERVICE_CLASSES = {
    "standard": StandardParcel,
    "express": ExpressParcel,
    "fragile": FragileParcel,
}


def make_parcel(parcel_id, sender, destination, weight_kg, service):
    """Create a parcel subclass instance based on case-insensitive service name."""
    cleaned = service.strip() if isinstance(service, str) else str(service)
    parcel_cls = SERVICE_CLASSES.get(cleaned.lower())
    if parcel_cls is None:
        raise ValueError(f"Unknown service: {cleaned}")
    return parcel_cls(parcel_id, sender, destination, weight_kg)

