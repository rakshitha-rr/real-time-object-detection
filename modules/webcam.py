"""Live webcam object detection utilities."""

from __future__ import annotations

import time
from typing import Any

import cv2
import streamlit as st

from modules.image_processing import run_yolo_on_bgr


def run_webcam_stream(
    yolo_model: Any,
    camera_index: int = 0,
    conf_threshold: float = 0.25,
    iou_threshold: float = 0.35,
    frame_placeholder: Any = None,
    metrics_placeholder: Any = None,
    detections_placeholder: Any = None,
    stop_flag_key: str = "webcam_running",
) -> None:
    """Capture webcam frames and run real-time YOLOv8n detection until stopped."""
    cap = cv2.VideoCapture(camera_index)
    if not cap.isOpened():
        cap.release()
        st.session_state[stop_flag_key] = False
        st.error(
            f"Unable to access camera (index {camera_index}). "
            "Please check that a webcam is connected, not in use by another app, "
            "and that camera permissions are granted."
        )
        return

    try:
        prev_time = time.perf_counter()
        while st.session_state.get(stop_flag_key, False):
            ret, frame_bgr = cap.read()
            if not ret or frame_bgr is None:
                st.warning("Failed to read frame from webcam. Stopping stream.")
                st.session_state[stop_flag_key] = False
                break

            annotated_bgr, detections = run_yolo_on_bgr(
                frame_bgr,
                yolo_model,
                conf_threshold=conf_threshold,
                iou_threshold=iou_threshold,
            )
            annotated_rgb = cv2.cvtColor(annotated_bgr, cv2.COLOR_BGR2RGB)

            now = time.perf_counter()
            fps = 1.0 / max(now - prev_time, 1e-6)
            prev_time = now

            if frame_placeholder is not None:
                frame_placeholder.image(
                    annotated_rgb,
                    channels="RGB",
                    use_container_width=True,
                )

            if metrics_placeholder is not None:
                metrics_placeholder.markdown(
                    f"**FPS:** `{fps:.1f}` &nbsp;|&nbsp; **Detected Objects:** `{len(detections)}`"
                )

            if detections_placeholder is not None:
                if detections:
                    summary = ", ".join(
                        f"{d.label} ({d.confidence:.2f})" for d in detections
                    )
                    detections_placeholder.info(f"Active detections: {summary}")
                else:
                    detections_placeholder.info("No objects detected in current frame.")

            # Yield briefly to keep UI responsive
            time.sleep(0.01)
    finally:
        cap.release()
