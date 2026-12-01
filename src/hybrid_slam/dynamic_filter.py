"""YOLO-based dynamic-object masking. By default, masks the COCO person class."""
import numpy as np

class DynamicObjectFilter:
    def __init__(self, weights="yolov8n.pt", confidence=0.35, class_ids=(0,)):
        try:
            from ultralytics import YOLO
        except ImportError as exc:
            raise ImportError("Install ultralytics: pip install ultralytics") from exc
        self.model = YOLO(weights)
        self.confidence = float(confidence)
        self.class_ids = set(class_ids)

    def make_static_mask(self, image):
        """Returns uint8 mask: 255=static/usable, 0=detected dynamic region."""
        h, w = image.shape[:2]
        mask = np.full((h, w), 255, dtype=np.uint8)
        result = self.model.predict(image, conf=self.confidence, verbose=False)[0]
        if result.boxes is None:
            return mask
        for box in result.boxes:
            cls_id = int(box.cls.item())
            if cls_id not in self.class_ids:
                continue
            x1, y1, x2, y2 = map(int, box.xyxy[0].tolist())
            x1, x2 = max(0, x1), min(w, x2)
            y1, y2 = max(0, y1), min(h, y2)
            mask[y1:y2, x1:x2] = 0
        return mask
