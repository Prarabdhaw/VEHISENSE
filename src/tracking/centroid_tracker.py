
import numpy as np


class CentroidTracker:
    """
    Class-aware centroid tracker for VEHISENSE.

    Features:
    - Unique tracking IDs
    - Class-aware matching
    - Centroid-distance matching
    - Bounding-box IoU matching
    - Temporary ID retention
    - Immediate hiding of stale bounding boxes
    - Automatic removal of disappeared tracks
    """

    def __init__(
        self,
        max_disappeared=10,
        max_distance=150,
        min_iou=0.05
    ):
        self.next_object_id = 0

        self.objects = {}
        self.disappeared = {}

        self.max_disappeared = max_disappeared
        self.max_distance = max_distance
        self.min_iou = min_iou

    @staticmethod
    def calculate_iou(box_a, box_b):
        """Calculate Intersection over Union of two bounding boxes."""

        ax1, ay1, ax2, ay2 = box_a
        bx1, by1, bx2, by2 = box_b

        x_left = max(ax1, bx1)
        y_top = max(ay1, by1)
        x_right = min(ax2, bx2)
        y_bottom = min(ay2, by2)

        intersection_width = max(0, x_right - x_left)
        intersection_height = max(0, y_bottom - y_top)

        intersection = intersection_width * intersection_height

        area_a = max(0, ax2 - ax1) * max(0, ay2 - ay1)
        area_b = max(0, bx2 - bx1) * max(0, by2 - by1)

        union = area_a + area_b - intersection

        if union <= 0:
            return 0.0

        return intersection / union

    @staticmethod
    def calculate_centroid(box):
        """Calculate the center point of a bounding box."""

        x1, y1, x2, y2 = box

        center_x = int((x1 + x2) / 2)
        center_y = int((y1 + y2) / 2)

        return (center_x, center_y)

    def register(self, centroid, class_id, bbox):
        """Register a newly detected vehicle."""

        object_id = self.next_object_id

        self.objects[object_id] = {
            "centroid": centroid,
            "class_id": int(class_id),
            "bbox": tuple(map(int, bbox)),
            "visible": True
        }

        self.disappeared[object_id] = 0

        self.next_object_id += 1

    def deregister(self, object_id):
        """Remove a vehicle from active tracking."""

        self.objects.pop(object_id, None)
        self.disappeared.pop(object_id, None)

    def update(self, boxes, class_ids):
        """
        Update tracker using current-frame YOLO detections.

        Parameters:
            boxes: List of [x1, y1, x2, y2]
            class_ids: List of class IDs

        Returns:
            Dictionary of active tracked objects.
        """

        if len(boxes) != len(class_ids):
            raise ValueError(
                "Number of bounding boxes must match number of class IDs."
            )

        # Hide all previously detected objects.
        # They become visible again only if matched this frame.
        for object_id in self.objects:
            self.objects[object_id]["visible"] = False

        # Handle frames without detections.
        if len(boxes) == 0:

            for object_id in list(self.disappeared.keys()):
                self.disappeared[object_id] += 1

                if self.disappeared[object_id] > self.max_disappeared:
                    self.deregister(object_id)

            return self.objects

        # Normalize input detections.
        boxes = [
            tuple(map(int, box))
            for box in boxes
        ]

        class_ids = [
            int(class_id)
            for class_id in class_ids
        ]

        input_centroids = [
            self.calculate_centroid(box)
            for box in boxes
        ]

        # If there are no existing tracks, register all detections.
        if len(self.objects) == 0:

            for centroid, class_id, bbox in zip(
                input_centroids, class_ids, boxes
            ):
                self.register(centroid, class_id, bbox)

            return self.objects

        object_ids = list(self.objects.keys())

        # Generate possible matches.
        possible_matches = []

        for object_id in object_ids:

            old_object = self.objects[object_id]

            for detection_index, (centroid, class_id, bbox) in enumerate(
                zip(input_centroids, class_ids, boxes)
            ):

                # Never match different vehicle classes.
                if old_object["class_id"] != class_id:
                    continue

                old_centroid = np.array(
                    old_object["centroid"], dtype=float
                )

                new_centroid = np.array(
                    centroid, dtype=float
                )

                distance = np.linalg.norm(
                    old_centroid - new_centroid
                )

                iou = self.calculate_iou(
                    old_object["bbox"], bbox
                )

                # Accept a match if it is spatially close
                # OR the bounding boxes overlap sufficiently.
                if distance <= self.max_distance or iou >= self.min_iou:

                    possible_matches.append(
                        (distance, -iou, object_id, detection_index)
                    )

        # Prioritize nearby, overlapping matches.
        possible_matches.sort()

        used_objects = set()
        used_detections = set()

        # Greedy one-to-one assignment.
        for distance, negative_iou, object_id, detection_index in possible_matches:

            if object_id in used_objects:
                continue

            if detection_index in used_detections:
                continue

            # Update existing track.
            self.objects[object_id]["centroid"] = (
                input_centroids[detection_index]
            )

            self.objects[object_id]["bbox"] = (
                boxes[detection_index]
            )

            self.objects[object_id]["visible"] = True

            self.disappeared[object_id] = 0

            used_objects.add(object_id)
            used_detections.add(detection_index)

        # Mark unmatched objects as disappeared.
        for object_id in object_ids:

            if object_id not in used_objects:

                self.disappeared[object_id] += 1

                if self.disappeared[object_id] > self.max_disappeared:
                    self.deregister(object_id)

        # Register unmatched detections as new vehicles.
        for detection_index in range(len(boxes)):

            if detection_index not in used_detections:

                self.register(
                    input_centroids[detection_index],
                    class_ids[detection_index],
                    boxes[detection_index]
                )

        return self.objects
