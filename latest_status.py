from dataclasses import dataclass
from datetime import datetime

# Breaks ties when two scans share a timestamp: the further-along status wins.
STATUS_RANK = {"picked_up": 1, "in_transit": 2, "delivered": 3}


@dataclass(frozen=True)
class ScanEvent:
    event_id: str
    shipment_id: str
    status: str
    time: datetime


# Speed: one pass, O(n) time. Memory is O(number of shipments), not O(number of events), so it works on a stream;
# at a scale one machine can't hold, partition by shipment ID and run this per partition.
def latest_status(events):
    best = {}
    for e in events:
        key = (e.time, STATUS_RANK.get(e.status, 0), e.event_id)
        current = best.get(e.shipment_id)
        if current is None or key > current[0]:
            best[e.shipment_id] = (key, e.status)
    return {shipment: status for shipment, (_, status) in best.items()}
