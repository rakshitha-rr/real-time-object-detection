"""Unit tests for modular components and graceful missing-model handling."""

from __future__ import annotations

import io
from pathlib import Path

import numpy as np
from PIL import Image

from modules.image_processing import (
    DetectionItem,
    analyze_image,
    decode_uploaded_image,
    draw_detections_bgr,
)
from modules.model_loader import (
    VOC_CLASSES,
    check_artifacts_status,
    load_mobilenet_model,
    load_prediction_pipeline,
    load_thresholds,
    load_yolo_model,
)


def test_voc_classes_count():
    assert len(VOC_CLASSES) == 20
    assert "person" in VOC_CLASSES
    assert "car" in VOC_CLASSES


def test_missing_artifacts_graceful():
    status = check_artifacts_status()
    if not status.all_ready:
        missing = status.missing_files()
        assert len(missing) >= 1

    if not status.yolo_exists:
        model, err = load_yolo_model()
        assert model is None
        assert err is not None and "missing" in err.lower()

    if not status.mobilenet_exists:
        model, err = load_mobilenet_model()
        assert model is None
        assert err is not None and "missing" in err.lower()

    if not status.thresholds_exists:
        thr, err = load_thresholds()
        assert thr is None
        assert err is not None and "missing" in err.lower()

    if not status.pipeline_exists:
        mod, err = load_prediction_pipeline()
        assert mod is None
        assert err is not None


def test_decode_uploaded_image_and_analyze_without_models():
    img = Image.new("RGB", (320, 240), color=(40, 120, 200))
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    buf.seek(0)

    rgb = decode_uploaded_image(buf)
    assert rgb.shape == (240, 320, 3)

    result = analyze_image(
        image_rgb=rgb,
        yolo_model=None,
        mobilenet_model=None,
        thresholds=None,
    )
    assert result.annotated_rgb.shape == (240, 320, 3)
    assert result.detections == []
    assert result.classifications == []
    assert len(result.warnings) == 2


def test_draw_detections_bgr():
    frame = np.zeros((240, 320, 3), dtype=np.uint8)
    dets = [
        DetectionItem(class_id=0, label="aeroplane", confidence=0.88, bbox=(20, 30, 150, 160)),
        DetectionItem(class_id=14, label="person", confidence=0.72, bbox=(180, 50, 250, 210)),
    ]
    out = draw_detections_bgr(frame, dets)
    assert out.shape == frame.shape
    assert np.any(out > 0)
