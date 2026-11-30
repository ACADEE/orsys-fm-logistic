from collections.abc import Iterable
from typing import TypedDict


class TransportEvent(TypedDict):
    carrier_id: str
    event_id: str
    shipment_id: str
    status: str


def events_to_publish(events: Iterable[TransportEvent]) -> list[TransportEvent]:
    """Prepare a carrier batch for publication to the tracking dashboard."""
    return list(events)
