"""Model and pipeline loading utilities with graceful missing-file handling."""

from __future__ import annotations

import importlib.util
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Optional

import numpy as np

# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent
MODELS_DIR = BASE_DIR / "models"
OUTPUTS_DIR = BASE_DIR / "outputs"
ASSETS_DIR = BASE_DIR / "assets"

# Expected artifact paths
MOBILENET_PATH = MODELS_DIR / "mobilenetv2_finetuned.keras"
YOLO_PATH = MODELS_DIR / "yolov8n_voc2007.pt"
THRESHOLDS_PATH = MODELS_DIR / "optimized_thresholds_C.npy"
PIPELINE_PATH = BASE_DIR / "prediction_pipeline.py"

# Standard PASCAL VOC 2007 20 object categories (alphabetical order)
VOC_CLASSES: list[str] = [
    "aeroplane",
    "bicycle",
    "bird",
    "boat",
    "bottle",
    "bus",
    "car",
    "cat",
    "chair",
    "cow",
    "diningtable",
    "dog",
    "horse",
    "motorbike",
    "person",
    "pottedplant",
    "sheep",
    "sofa",
    "train",
    "tvmonitor",
]


@dataclass
class ArtifactStatus:
    """Represents the availability of required model and pipeline files."""

    yolo_exists: bool
    mobilenet_exists: bool
    thresholds_exists: bool
    pipeline_exists: bool

    @property
    def detection_ready(self) -> bool:
        return self.yolo_exists

    @property
    def classification_ready(self) -> bool:
        return self.mobilenet_exists and self.thresholds_exists

    @property
    def all_ready(self) -> bool:
        return (
            self.yolo_exists
            and self.mobilenet_exists
            and self.thresholds_exists
            and self.pipeline_exists
        )

    def missing_files(self) -> list[str]:
        missing: list[str] = []
        if not self.yolo_exists:
            missing.append("models/yolov8n_voc2007.pt")
        if not self.mobilenet_exists:
            missing.append("models/mobilenetv2_finetuned.keras")
        if not self.thresholds_exists:
            missing.append("models/optimized_thresholds_C.npy")
        if not self.pipeline_exists:
            missing.append("prediction_pipeline.py")
        return missing


def check_artifacts_status() -> ArtifactStatus:
    """Check which required model and pipeline files exist on disk."""
    return ArtifactStatus(
        yolo_exists=YOLO_PATH.is_file(),
        mobilenet_exists=MOBILENET_PATH.is_file(),
        thresholds_exists=THRESHOLDS_PATH.is_file(),
        pipeline_exists=PIPELINE_PATH.is_file(),
    )


def load_prediction_pipeline() -> tuple[Optional[Any], Optional[str]]:
    """Dynamically import prediction_pipeline.py from the project root if present."""
    if not PIPELINE_PATH.is_file():
        return None, "prediction_pipeline.py not found in project root."
    try:
        spec = importlib.util.spec_from_file_location("prediction_pipeline", PIPELINE_PATH)
        if spec is None or spec.loader is None:
            return None, "Could not create module spec for prediction_pipeline.py."
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module, None
    except Exception as exc:
        return None, f"Failed to load prediction_pipeline.py: {exc}"


def load_yolo_model() -> tuple[Optional[Any], Optional[str]]:
    """Load the trained YOLOv8n model if available."""
    if not YOLO_PATH.is_file():
        return None, "YOLOv8n model file missing: models/yolov8n_voc2007.pt"
    try:
        from ultralytics import YOLO

        model = YOLO(str(YOLO_PATH))
        return model, None
    except Exception as exc:
        return None, f"Failed to load YOLOv8n model: {exc}"


def load_mobilenet_model() -> tuple[Optional[Any], Optional[str]]:
    """Load the fine-tuned MobileNetV2 Keras model if available."""
    if not MOBILENET_PATH.is_file():
        return None, "MobileNetV2 model file missing: models/mobilenetv2_finetuned.keras"
    try:
        import tensorflow as tf

        model = tf.keras.models.load_model(str(MOBILENET_PATH), compile=False)
        return model, None
    except Exception as exc:
        return None, f"Failed to load MobileNetV2 model: {exc}"


def load_thresholds() -> tuple[Optional[np.ndarray], Optional[str]]:
    """Load optimized classification thresholds if available."""
    if not THRESHOLDS_PATH.is_file():
        return None, "Optimized thresholds file missing: models/optimized_thresholds_C.npy"
    try:
        thresholds = np.load(str(THRESHOLDS_PATH))
        return thresholds, None
    except Exception as exc:
        return None, f"Failed to load thresholds: {exc}"
