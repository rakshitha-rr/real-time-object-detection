"""Video upload, frame-by-frame detection, and export utilities."""

from __future__ import annotations

import tempfile
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Optional

import cv2
import streamlit as st

from modules.image_processing import run_yolo_on_bgr
from modules.model_loader import OUTPUTS_DIR


@dataclass
class VideoProcessingSummary:
    """Summary returned after processing or stopping a video."""

    output_path: Optional[Path]
    total_frames: int
    processed_frames: int
    width: int
    height: int
    fps: float
    detected_counts: dict[str, int]
    stopped_early: bool


def _create_video_writer(
    output_path: Path,
    fps: float,
    width: int,
    height: int,
) -> Optional[cv2.VideoWriter]:
    """Create a VideoWriter preserving dimensions and FPS with codec fallbacks."""
    safe_fps = fps if fps and fps > 0 else 24.0
    for codec in ("mp4v", "avc1", "XVID"):
        fourcc = cv2.VideoWriter_fourcc(*codec)
        writer = cv2.VideoWriter(str(output_path), fourcc, safe_fps, (width, height))
        if writer.isOpened():
            return writer
        writer.release()
    return None


def process_uploaded_video(
    uploaded_video: Any,
    yolo_model: Any,
    conf_threshold: float = 0.25,
    iou_threshold: float = 0.35,
    frame_placeholder: Any = None,
    progress_bar: Any = None,
    status_placeholder: Any = None,
) -> Optional[VideoProcessingSummary]:
    """Process an uploaded video frame-by-frame using OpenCV and YOLOv8n."""
    OUTPUTS_DIR.mkdir(parents=True, exist_ok=True)
    suffix = Path(uploaded_video.name).suffix or ".mp4"

    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp_in:
        tmp_in.write(uploaded_video.getbuffer())
        input_path = Path(tmp_in.name)

    timestamp = time.strftime("%Y%m%d_%H%M%S")
    output_path = OUTPUTS_DIR / f"detected_{Path(uploaded_video.name).stem}_{timestamp}.mp4"

    cap = cv2.VideoCapture(str(input_path))
    if not cap.isOpened():
        cap.release()
        input_path.unlink(missing_ok=True)
        st.error("Unable to open the uploaded video file. Please try another MP4, AVI, or MOV file.")
        return None

    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = float(cap.get(cv2.CAP_PROP_FPS) or 24.0)
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT) or 0)

    writer = _create_video_writer(output_path, fps, width, height)
    if writer is None:
        cap.release()
        input_path.unlink(missing_ok=True)
        st.error("Failed to initialize video writer codec on this system.")
        return None

    processed_frames = 0
    detected_counts: dict[str, int] = {}
    stopped_early = False

    try:
        while st.session_state.get("video_processing_active", True):
            # Support pause/resume loop
            while st.session_state.get("video_processing_paused", False):
                if not st.session_state.get("video_processing_active", True):
                    stopped_early = True
                    break
                if status_placeholder is not None:
                    status_placeholder.warning(
                        f"Paused at frame {processed_frames}"
                        + (f" / {total_frames}" if total_frames > 0 else "")
                    )
                time.sleep(0.15)

            if not st.session_state.get("video_processing_active", True):
                stopped_early = True
                break

            ret, frame_bgr = cap.read()
            if not ret or frame_bgr is None:
                break

            annotated_bgr, detections = run_yolo_on_bgr(
                frame_bgr,
                yolo_model,
                conf_threshold=conf_threshold,
                iou_threshold=iou_threshold,
            )
            writer.write(annotated_bgr)
            processed_frames += 1

            for det in detections:
                detected_counts[det.label] = detected_counts.get(det.label, 0) + 1

            # Update UI periodically to avoid slowing down throughput
            if processed_frames == 1 or processed_frames % 3 == 0:
                if frame_placeholder is not None:
                    annotated_rgb = cv2.cvtColor(annotated_bgr, cv2.COLOR_BGR2RGB)
                    frame_placeholder.image(
                        annotated_rgb,
                        channels="RGB",
                        use_container_width=True,
                    )
                if progress_bar is not None and total_frames > 0:
                    progress_bar.progress(min(1.0, processed_frames / total_frames))
                if status_placeholder is not None:
                    status_placeholder.info(
                        f"Processing frame {processed_frames}"
                        + (f" / {total_frames}" if total_frames > 0 else "")
                    )

        if progress_bar is not None and not stopped_early:
            progress_bar.progress(1.0)
    finally:
        cap.release()
        writer.release()
        input_path.unlink(missing_ok=True)

    return VideoProcessingSummary(
        output_path=output_path if output_path.is_file() else None,
        total_frames=total_frames,
        processed_frames=processed_frames,
        width=width,
        height=height,
        fps=fps,
        detected_counts=detected_counts,
        stopped_early=stopped_early,
    )
