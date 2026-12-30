"""Image detection and classification utilities."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Optional

import cv2
import numpy as np
from PIL import Image

from modules.model_loader import VOC_CLASSES

# Distinct, high-contrast BGR palette for bounding boxes
_PALETTE: list[tuple[int, int, int]] = [
    (56, 189, 248),
    (52, 211, 153),
    (251, 191, 36),
    (248, 113, 113),
    (167, 139, 250),
    (244, 114, 182),
    (96, 165, 250),
    (74, 222, 128),
]


@dataclass
class DetectionItem:
    """Single object detection result."""

    class_id: int
    label: str
    confidence: float
    bbox: tuple[int, int, int, int]  # (x1, y1, x2, y2)


@dataclass
class ClassificationItem:
    """Single class prediction from MobileNetV2."""

    label: str
    probability: float
    threshold: float
    predicted: bool


@dataclass
class ImageAnalysisResult:
    """Combined detection and classification result for an image."""

    annotated_rgb: np.ndarray
    detections: list[DetectionItem] = field(default_factory=list)
    classifications: list[ClassificationItem] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)


def decode_uploaded_image(uploaded_file: Any) -> np.ndarray:
    """Decode a Streamlit UploadedFile into an RGB NumPy array."""
    pil_img = Image.open(uploaded_file).convert("RGB")
    return np.array(pil_img)


def _get_color(class_id: int) -> tuple[int, int, int]:
    return _PALETTE[class_id % len(_PALETTE)]


def draw_detections_bgr(
    frame_bgr: np.ndarray,
    detections: list[DetectionItem],
) -> np.ndarray:
    """Draw bounding boxes and readable labels onto a BGR frame."""
    annotated = frame_bgr.copy()
    height, width = annotated.shape[:2]
    thickness = max(2, int(round(min(height, width) / 350)))
    font_scale = max(0.5, min(width, height) / 900)

    for det in detections:
        x1, y1, x2, y2 = det.bbox
        color = _get_color(det.class_id)
        cv2.rectangle(annotated, (x1, y1), (x2, y2), color, thickness)

        label_text = f"{det.label} {det.confidence:.2f}"
        (text_w, text_h), baseline = cv2.getTextSize(
            label_text, cv2.FONT_HERSHEY_SIMPLEX, font_scale, max(1, thickness - 1)
        )
        y_label_top = max(0, y1 - text_h - baseline - 6)
        cv2.rectangle(
            annotated,
            (x1, y_label_top),
            (min(width, x1 + text_w + 8), y1),
            color,
            -1,
        )
        cv2.putText(
            annotated,
            label_text,
            (x1 + 4, max(text_h + 2, y1 - baseline - 2)),
            cv2.FONT_HERSHEY_SIMPLEX,
            font_scale,
            (15, 23, 42),
            max(1, thickness - 1),
            cv2.LINE_AA,
        )
    return annotated


def run_yolo_on_bgr(
    frame_bgr: np.ndarray,
    yolo_model: Any,
    conf_threshold: float = 0.25,
    iou_threshold: float = 0.35,
) -> tuple[np.ndarray, list[DetectionItem]]:
    """Run YOLOv8n inference on a single BGR frame and return annotated BGR + detections."""
    results = yolo_model.predict(
        source=frame_bgr,
        conf=conf_threshold,
        iou=iou_threshold,
        verbose=False,
    )
    detections: list[DetectionItem] = []
    if results and len(results) > 0:
        res = results[0]
        names = getattr(res, "names", None) or getattr(yolo_model, "names", {})
        boxes = res.boxes
        if boxes is not None and len(boxes) > 0:
            xyxy = boxes.xyxy.cpu().numpy()
            confs = boxes.conf.cpu().numpy()
            clss = boxes.cls.cpu().numpy().astype(int)
            for box, conf, cls_id in zip(xyxy, confs, clss):
                x1, y1, x2, y2 = [int(round(v)) for v in box]
                if isinstance(names, dict):
                    label = str(names.get(cls_id, f"class_{cls_id}"))
                elif isinstance(names, list) and 0 <= cls_id < len(names):
                    label = str(names[cls_id])
                else:
                    label = (
                        VOC_CLASSES[cls_id]
                        if 0 <= cls_id < len(VOC_CLASSES)
                        else f"class_{cls_id}"
                    )
                detections.append(
                    DetectionItem(
                        class_id=int(cls_id),
                        label=label,
                        confidence=float(conf),
                        bbox=(x1, y1, x2, y2),
                    )
                )

    annotated_bgr = draw_detections_bgr(frame_bgr, detections)
    return annotated_bgr, detections


def run_mobilenet_classification(
    image_rgb: np.ndarray,
    mobilenet_model: Any,
    thresholds: np.ndarray,
    pipeline_module: Optional[Any] = None,
    class_names: Optional[list[str]] = None,
) -> list[ClassificationItem]:
    """Run MobileNetV2 classification using optimized thresholds.

    Matches the exact preprocessing and class ordering in prediction_pipeline.py:
    224x224 RGB resize, float32 normalized to [0.0, 1.0] (/ 255.0).
    """
    pipeline_classes = (
        getattr(pipeline_module, "CLASS_NAMES", None)
        if pipeline_module is not None
        else None
    )
    labels = class_names or pipeline_classes or VOC_CLASSES

    pil_img = Image.fromarray(image_rgb).convert("RGB").resize((224, 224))
    batch = np.asarray(pil_img, dtype=np.float32) / 255.0
    batch = np.expand_dims(batch, axis=0)

    preds = mobilenet_model.predict(batch, verbose=0)
    probs = np.asarray(preds).reshape(-1)
    thresh_arr = np.asarray(thresholds).reshape(-1)

    items: list[ClassificationItem] = []
    for idx, prob in enumerate(probs):
        label = labels[idx] if idx < len(labels) else f"class_{idx}"
        thr = float(thresh_arr[idx]) if idx < len(thresh_arr) else 0.5
        items.append(
            ClassificationItem(
                label=label,
                probability=float(prob),
                threshold=thr,
                predicted=bool(float(prob) >= thr),
            )
        )

    items.sort(key=lambda item: item.probability, reverse=True)
    return items


def analyze_image(
    image_rgb: np.ndarray,
    yolo_model: Optional[Any],
    mobilenet_model: Optional[Any],
    thresholds: Optional[np.ndarray],
    pipeline_module: Optional[Any] = None,
    conf_threshold: float = 0.25,
    iou_threshold: float = 0.35,
) -> ImageAnalysisResult:
    """Run full detection and classification pipeline on an RGB image."""
    warnings: list[str] = []
    frame_bgr = cv2.cvtColor(image_rgb, cv2.COLOR_RGB2BGR)

    detections: list[DetectionItem] = []
    if yolo_model is not None:
        annotated_bgr, detections = run_yolo_on_bgr(
            frame_bgr,
            yolo_model,
            conf_threshold=conf_threshold,
            iou_threshold=iou_threshold,
        )
        annotated_rgb = cv2.cvtColor(annotated_bgr, cv2.COLOR_BGR2RGB)
    else:
        annotated_rgb = image_rgb.copy()
        warnings.append("YOLOv8n model is not loaded; object detection was skipped.")

    classifications: list[ClassificationItem] = []
    if mobilenet_model is not None and thresholds is not None:
        classifications = run_mobilenet_classification(
            image_rgb,
            mobilenet_model,
            thresholds,
            pipeline_module=pipeline_module,
        )
    else:
        warnings.append(
            "MobileNetV2 model or optimized thresholds are not loaded; classification was skipped."
        )

    return ImageAnalysisResult(
        annotated_rgb=annotated_rgb,
        detections=detections,
        classifications=classifications,
        warnings=warnings,
    )
