import unittest

from transport_events import TransportEvent, events_to_publish


def make_event(
    event_id: str,
    status: str,
    *,
    carrier_id: str = "transporteur-a",
    shipment_id: str = "EXP-001",
) -> TransportEvent:
    return {
        "carrier_id": carrier_id,
        "event_id": event_id,
        "shipment_id": shipment_id,
        "status": status,
    }


class TransportEventsTests(unittest.TestCase):
    def test_empty_batch(self):
        self.assertEqual(events_to_publish([]), [])

    def test_keeps_separate_updates_for_the_same_shipment(self):
        in_transit = make_event("EVT-001", "IN_TRANSIT")
        delivered = make_event("EVT-002", "DELIVERED")

        self.assertEqual(events_to_publish([in_transit, delivered]), [in_transit, delivered])

    def test_publishes_a_replayed_delivery_only_once(self):
        delivered = make_event("EVT-002", "DELIVERED")

        self.assertEqual(events_to_publish([delivered, delivered.copy()]), [delivered])
