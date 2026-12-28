
class VehicleCounter:
    """
    VEHISENSE bidirectional vehicle counter.

    Detects vehicles crossing a virtual line and maintains
    separate entry, exit and occupancy statistics.
    """

    def __init__(
        self,
        line_start=(430, 420),
        line_end=(820, 420),
        entry_direction="down"
    ):
        self.line_start = line_start
        self.line_end = line_end
        self.entry_direction = entry_direction

        self.previous_positions = {}

        self.counts = {
            "car": {"IN": 0, "OUT": 0},
            "motorcycle": {"IN": 0, "OUT": 0}
        }

        self.counted_events = []

    def calculate_crossing(self, previous, current):
        """Check whether movement crosses the virtual line."""

        x1, y1 = previous
        x2, y2 = current

        lx1, ly1 = self.line_start
        lx2, ly2 = self.line_end

        # Horizontal counting line.
        if y1 == y2:
            return None

        # Check whether the centroid crossed the line.
        if not (
            (y1 < ly1 <= y2) or
            (y2 < ly1 <= y1)
        ):
            return None

        # Find the horizontal intersection position.
        ratio = (ly1 - y1) / (y2 - y1)
        crossing_x = x1 + ratio * (x2 - x1)

        if min(lx1, lx2) <= crossing_x <= max(lx1, lx2):
            return "down" if y2 > y1 else "up"

        return None

    def update(self, tracked_objects):
        """Process visible tracked vehicles."""

        events = []

        for object_id, data in tracked_objects.items():

            if not data["visible"]:
                continue

            class_id = data["class_id"]

            class_name = {
                0: "car",
                1: "motorcycle"
            }.get(class_id)

            if class_name is None:
                continue

            current = data["centroid"]
            previous = self.previous_positions.get(object_id)

            if previous is not None:

                direction = self.calculate_crossing(
                    previous, current
                )

                if direction is not None:

                    if direction == self.entry_direction:
                        event = "IN"
                    else:
                        event = "OUT"

                    self.counts[class_name][event] += 1

                    event_data = {
                        "id": object_id,
                        "class": class_name,
                        "direction": event
                    }

                    events.append(event_data)
                    self.counted_events.append(event_data)

            self.previous_positions[object_id] = current

        # Remove position history for tracks no longer registered.
        active_ids = set(tracked_objects.keys())

        for object_id in list(self.previous_positions.keys()):
            if object_id not in active_ids:
                del self.previous_positions[object_id]

        return events

    def get_occupancy(self):
        """Calculate occupancy separately for each vehicle class."""

        car_occupancy = (
            self.counts["car"]["IN"] -
            self.counts["car"]["OUT"]
        )

        motorcycle_occupancy = (
            self.counts["motorcycle"]["IN"] -
            self.counts["motorcycle"]["OUT"]
        )

        return {
            "car": car_occupancy,
            "motorcycle": motorcycle_occupancy,
            "total": car_occupancy + motorcycle_occupancy
        }
