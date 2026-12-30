"""Streamlit application for Real-Time Object Detection and Classification System."""

from __future__ import annotations

from pathlib import Path

import pandas as pd
import streamlit as st

from modules.image_processing import analyze_image, decode_uploaded_image
from modules.model_loader import (
    VOC_CLASSES,
    ArtifactStatus,
    check_artifacts_status,
    load_mobilenet_model,
    load_prediction_pipeline,
    load_thresholds,
    load_yolo_model,
)
from modules.ui_components import (
    render_animated_hero_banner,
    render_animated_mode_illustration,
    render_snowfall_overlay,
)
from modules.video_processing import process_uploaded_video
from modules.webcam import run_webcam_stream

st.set_page_config(
    page_title="Real-Time Object Detection & Classification",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Modern glassmorphism, ambient particle animation, and presentation-ready CSS
st.markdown(
    """
    <style>
    /* Ambient subtle floating particles (snow-like presentation backdrop) */
    .stApp {
        background: radial-gradient(circle at 15% 15%, rgba(56, 189, 248, 0.10), transparent 35%),
                    radial-gradient(circle at 85% 20%, rgba(129, 140, 248, 0.10), transparent 35%),
                    radial-gradient(circle at 50% 85%, rgba(16, 185, 129, 0.08), transparent 40%),
                    #0b1120;
    }

    @keyframes floatParticles {
        0% { transform: translateY(0px) translateX(0px); opacity: 0.35; }
        50% { transform: translateY(-18px) translateX(8px); opacity: 0.75; }
        100% { transform: translateY(0px) translateX(0px); opacity: 0.35; }
    }

    .hero-banner {
        position: relative;
        overflow: hidden;
        padding: 1.5rem 1.75rem;
        border-radius: 1rem;
        background: linear-gradient(135deg, rgba(15, 23, 42, 0.92), rgba(30, 41, 59, 0.85));
        border: 1px solid rgba(56, 189, 248, 0.28);
        box-shadow: 0 12px 32px rgba(2, 6, 23, 0.55), inset 0 1px 0 rgba(255, 255, 255, 0.06);
        margin-bottom: 1.25rem;
    }
    .hero-banner::before {
        content: "";
        position: absolute;
        inset: 0;
        background-image:
            radial-gradient(2px 2px at 12% 25%, rgba(255, 255, 255, 0.55), transparent),
            radial-gradient(2px 2px at 28% 70%, rgba(56, 189, 248, 0.65), transparent),
            radial-gradient(1.5px 1.5px at 45% 30%, rgba(255, 255, 255, 0.45), transparent),
            radial-gradient(2px 2px at 65% 65%, rgba(167, 139, 250, 0.6), transparent),
            radial-gradient(1.5px 1.5px at 82% 22%, rgba(52, 211, 153, 0.6), transparent),
            radial-gradient(2px 2px at 92% 75%, rgba(255, 255, 255, 0.5), transparent);
        animation: floatParticles 7s ease-in-out infinite;
        pointer-events: none;
    }
    .hero-badge {
        display: inline-block;
        padding: 0.25rem 0.7rem;
        border-radius: 999px;
        font-size: 0.74rem;
        font-weight: 700;
        letter-spacing: 0.08em;
        text-transform: uppercase;
        color: #38bdf8;
        background: rgba(56, 189, 248, 0.14);
        border: 1px solid rgba(56, 189, 248, 0.35);
        margin-bottom: 0.65rem;
    }
    .hero-banner h1 {
        margin: 0;
        font-size: 2rem;
        font-weight: 800;
        background: linear-gradient(90deg, #f8fafc 0%, #7dd3fc 55%, #a78bfa 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        letter-spacing: -0.02em;
    }
    .hero-banner p {
        margin: 0.4rem 0 0 0;
        color: #cbd5e1;
        font-size: 0.98rem;
    }

    .kpi-card {
        background: rgba(17, 24, 39, 0.72);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(148, 163, 184, 0.18);
        border-radius: 0.85rem;
        padding: 0.9rem 1.1rem;
        box-shadow: 0 6px 18px rgba(2, 6, 23, 0.35);
        transition: transform 0.2s ease, border-color 0.2s ease;
    }
    .kpi-card:hover {
        transform: translateY(-2px);
        border-color: rgba(56, 189, 248, 0.45);
    }
    .kpi-label {
        font-size: 0.76rem;
        text-transform: uppercase;
        letter-spacing: 0.06em;
        color: #94a3b8;
        font-weight: 600;
    }
    .kpi-value {
        font-size: 1.35rem;
        font-weight: 700;
        color: #f8fafc;
        margin-top: 0.15rem;
    }
    .kpi-sub {
        font-size: 0.8rem;
        color: #38bdf8;
        margin-top: 0.1rem;
    }

    .section-card {
        background: rgba(15, 23, 42, 0.65);
        border: 1px solid rgba(148, 163, 184, 0.18);
        border-radius: 0.9rem;
        padding: 1rem 1.2rem;
        margin-bottom: 1rem;
    }

    .pred-chip {
        display: inline-block;
        padding: 0.32rem 0.78rem;
        margin: 0.22rem 0.35rem 0.22rem 0;
        border-radius: 999px;
        font-size: 0.86rem;
        font-weight: 600;
        color: #ecfdf5;
        background: linear-gradient(135deg, rgba(16, 185, 129, 0.28), rgba(56, 189, 248, 0.22));
        border: 1px solid rgba(52, 211, 153, 0.5);
    }

    .live-badge {
        display: inline-flex;
        align-items: center;
        gap: 0.45rem;
        padding: 0.28rem 0.75rem;
        border-radius: 999px;
        font-size: 0.8rem;
        font-weight: 700;
        background: rgba(239, 68, 68, 0.18);
        color: #fca5a5;
        border: 1px solid rgba(239, 68, 68, 0.45);
    }

    /* Polish primary buttons */
    div.stButton > button[kind="primary"], div.stDownloadButton > button[kind="primary"] {
        background: linear-gradient(135deg, #0284c7, #6366f1);
        border: none;
        color: #ffffff;
        font-weight: 600;
        border-radius: 0.6rem;
        box-shadow: 0 4px 14px rgba(56, 189, 248, 0.3);
    }
    div.stButton > button[kind="primary"]:hover, div.stDownloadButton > button[kind="primary"]:hover {
        background: linear-gradient(135deg, #0ea5e9, #818cf8);
        box-shadow: 0 6px 20px rgba(56, 189, 248, 0.45);
    }
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_resource(show_spinner="Loading YOLOv8n detection model...")
def get_yolo_model():
    return load_yolo_model()


@st.cache_resource(show_spinner="Loading MobileNetV2 classification model...")
def get_mobilenet_model():
    return load_mobilenet_model()


@st.cache_resource(show_spinner="Loading optimized classification thresholds...")
def get_thresholds():
    return load_thresholds()


@st.cache_resource(show_spinner=False)
def get_pipeline_module():
    return load_prediction_pipeline()


def render_hero_and_kpis(status: ArtifactStatus, conf_threshold: float, iou_threshold: float) -> None:
    """Render the animated AI robot hero banner and KPI summary strip."""
    render_animated_hero_banner()

    k1, k2, k3, k4 = st.columns(4)
    with k1:
        st.markdown(
            """
            <div class="kpi-card">
                <div class="kpi-label">Object Detector</div>
                <div class="kpi-value">YOLOv8n</div>
                <div class="kpi-sub">mAP@50: 70.50% • 2.8 ms/img</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with k2:
        st.markdown(
            """
            <div class="kpi-card">
                <div class="kpi-label">Image Classifier</div>
                <div class="kpi-value">MobileNetV2</div>
                <div class="kpi-sub">Micro F1: 62.28% • 224×224 RGB</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with k3:
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-label">Active Thresholds</div>
                <div class="kpi-value">Conf {conf_threshold:.2f} / IoU {iou_threshold:.2f}</div>
                <div class="kpi-sub">20 Class-Tuned Thresholds</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with k4:
        ready_text = "All Models Ready" if status.all_ready else "Partial / Standby"
        ready_sub = "4 / 4 Artifacts Loaded" if status.all_ready else f"{4 - len(status.missing_files())} / 4 Artifacts Found"
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-label">Pipeline Status</div>
                <div class="kpi-value">{ready_text}</div>
                <div class="kpi-sub">{ready_sub}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    st.markdown("<div style='height: 0.75rem;'></div>", unsafe_allow_html=True)


def render_missing_artifacts_notice(status: ArtifactStatus) -> None:
    """Display a clear, actionable notice when model/pipeline files are missing."""
    missing = status.missing_files()
    if not missing:
        return
    with st.expander("Missing Model or Pipeline Files (Action Required)", expanded=True):
        st.warning(
            "Some required files from `Member5_Final_Deliverables` are not present in the workspace yet. "
            "Place the following files in their target paths and click **Reload Models** in the sidebar:"
        )
        for item in missing:
            st.markdown(f"- `{item}`")


def render_sidebar(status: ArtifactStatus) -> tuple[str, float, float, int, bool]:
    """Render navigation, model status, and inference controls in the sidebar."""
    st.sidebar.markdown("## 🎯 Vision Control Panel")
    st.sidebar.caption("Navigate modes & tune inference parameters")

    section = st.sidebar.radio(
        "Select Mode",
        options=["Image Detection", "Live Webcam", "Video Detection"],
        index=0,
    )

    st.sidebar.divider()
    st.sidebar.subheader("Inference Settings")
    conf_threshold = st.sidebar.slider(
        "YOLO Confidence Threshold",
        min_value=0.05,
        max_value=0.95,
        value=0.25,
        step=0.05,
    )
    iou_threshold = st.sidebar.slider(
        "YOLO IoU Threshold",
        min_value=0.10,
        max_value=0.95,
        value=0.35,
        step=0.05,
    )
    camera_index = int(
        st.sidebar.number_input(
            "Webcam Device Index",
            min_value=0,
            max_value=10,
            value=0,
            step=1,
        )
    )

    st.sidebar.divider()
    st.sidebar.subheader("System Status")
    checks = [
        ("YOLOv8n (`yolov8n_voc2007.pt`)", status.yolo_exists),
        ("MobileNetV2 (`mobilenetv2_finetuned.keras`)", status.mobilenet_exists),
        ("Thresholds (`optimized_thresholds_C.npy`)", status.thresholds_exists),
        ("Pipeline (`prediction_pipeline.py`)", status.pipeline_exists),
    ]
    for label, ok in checks:
        icon = "✅" if ok else "❌"
        st.sidebar.markdown(f"{icon} {label}")

    snow_enabled = st.sidebar.toggle("Ambient Snowfall ❄️", value=True)
    col_sb1, col_sb2 = st.sidebar.columns(2)
    if col_sb1.button("Reload Models", use_container_width=True):
        st.cache_resource.clear()
        st.rerun()
    if col_sb2.button("Celebrate 🎉", use_container_width=True):
        st.snow()

    st.sidebar.caption(f"Dataset: PASCAL VOC 2007 ({len(VOC_CLASSES)} classes)")
    return section, conf_threshold, iou_threshold, camera_index, snow_enabled


def render_image_detection_page(
    conf_threshold: float,
    iou_threshold: float,
) -> None:
    """Feature A: Image Upload, YOLOv8n Detection, and MobileNetV2 Classification."""
    st.subheader("🖼️ Image Upload and Detection")
    st.write(
        "Upload a **JPG**, **JPEG**, or **PNG** image to run **YOLOv8n** object localization "
        "and **MobileNetV2** multi-label classification with class-optimized thresholds."
    )

    uploaded_file = st.file_uploader(
        "Choose an image",
        type=["jpg", "jpeg", "png"],
        key="image_uploader",
    )

    if uploaded_file is None:
        render_animated_mode_illustration("image")
        return

    try:
        image_rgb = decode_uploaded_image(uploaded_file)
    except Exception as exc:
        st.error(f"Could not read the uploaded image: {exc}")
        return

    yolo_model, yolo_err = get_yolo_model()
    mobilenet_model, mobilenet_err = get_mobilenet_model()
    thresholds, thresh_err = get_thresholds()
    pipeline_mod, _ = get_pipeline_module()

    for err in (yolo_err, mobilenet_err, thresh_err):
        if err:
            st.warning(err)

    with st.spinner("Running object detection and classification..."):
        result = analyze_image(
            image_rgb=image_rgb,
            yolo_model=yolo_model,
            mobilenet_model=mobilenet_model,
            thresholds=thresholds,
            pipeline_module=pipeline_mod,
            conf_threshold=conf_threshold,
            iou_threshold=iou_threshold,
        )

    col_orig, col_proc = st.columns(2)
    with col_orig:
        st.markdown("**Original Input**")
        st.image(image_rgb, channels="RGB", use_container_width=True)
    with col_proc:
        st.markdown("**Annotated Output**")
        st.image(result.annotated_rgb, channels="RGB", use_container_width=True)

    st.divider()
    res_col1, res_col2 = st.columns(2)

    with res_col1:
        st.markdown("### 📦 Object Detection (YOLOv8n)")
        if yolo_model is None:
            st.info("YOLOv8n model not loaded.")
        elif not result.detections:
            st.info(
                "No objects were detected above the current confidence threshold "
                f"({conf_threshold:.2f}). Try lowering the confidence threshold in the sidebar."
            )
        else:
            det_df = pd.DataFrame(
                [
                    {
                        "Object": d.label,
                        "Confidence": round(d.confidence, 4),
                        "Bounding Box (x1, y1, x2, y2)": str(d.bbox),
                    }
                    for d in result.detections
                ]
            )
            st.dataframe(
                det_df,
                use_container_width=True,
                hide_index=True,
                column_config={
                    "Confidence": st.column_config.ProgressColumn(
                        "Confidence",
                        min_value=0.0,
                        max_value=1.0,
                        format="%.2f",
                    )
                },
            )

    with res_col2:
        st.markdown("### 🏷️ Image Classification (MobileNetV2)")
        if mobilenet_model is None or thresholds is None:
            st.info("MobileNetV2 model or optimized thresholds not loaded.")
        elif not result.classifications:
            st.info("No classification outputs produced.")
        else:
            predicted_items = [c for c in result.classifications if c.predicted]
            if predicted_items:
                chips_html = "".join(
                    f'<span class="pred-chip">{c.label} • {c.probability:.1%}</span>'
                    for c in predicted_items
                )
                st.markdown(f"**Predicted Classes:**<br>{chips_html}", unsafe_allow_html=True)
            else:
                st.info("No classes exceeded their optimized threshold.")

            cls_df = pd.DataFrame(
                [
                    {
                        "Class": c.label,
                        "Probability": round(c.probability, 4),
                        "Threshold": round(c.threshold, 4),
                        "Match": "✅" if c.predicted else "—",
                    }
                    for c in result.classifications[:10]
                ]
            )
            st.dataframe(
                cls_df,
                use_container_width=True,
                hide_index=True,
                column_config={
                    "Probability": st.column_config.ProgressColumn(
                        "Probability",
                        min_value=0.0,
                        max_value=1.0,
                        format="%.2f",
                    )
                },
            )


def render_webcam_page(
    conf_threshold: float,
    iou_threshold: float,
    camera_index: int,
) -> None:
    """Feature B: Live Webcam Detection (Browser Camera for Cloud + OpenCV for Localhost)."""
    st.subheader("📹 Live Webcam Detection")
    st.write(
        "Use **Browser Camera** on Streamlit Cloud / mobile, or **Local OpenCV Stream** "
        "when running `streamlit run app.py` locally on your PC."
    )

    yolo_model, yolo_err = get_yolo_model()
    if yolo_err or yolo_model is None:
        st.error(yolo_err or "YOLOv8n model is required for live webcam detection.")
        return

    cam_mode = st.radio(
        "Camera Mode",
        options=["Browser Camera (Cloud & Mobile)", "Local OpenCV Stream (Localhost Only)"],
        horizontal=True,
    )

    if cam_mode == "Browser Camera (Cloud & Mobile)":
        cam_file = st.camera_input("Allow camera access and capture a frame")
        if cam_file is None:
            render_animated_mode_illustration("webcam")
            return

        image_rgb = decode_uploaded_image(cam_file)
        mobilenet_model, _ = get_mobilenet_model()
        thresholds, _ = get_thresholds()
        pipeline_mod, _ = get_pipeline_module()

        with st.spinner("Detecting objects in webcam frame..."):
            result = analyze_image(
                image_rgb=image_rgb,
                yolo_model=yolo_model,
                mobilenet_model=mobilenet_model,
                thresholds=thresholds,
                pipeline_module=pipeline_mod,
                conf_threshold=conf_threshold,
                iou_threshold=iou_threshold,
            )

        st.image(result.annotated_rgb, channels="RGB", use_container_width=True)
        if result.detections:
            det_df = pd.DataFrame(
                [
                    {
                        "Object": d.label,
                        "Confidence": round(d.confidence, 4),
                        "Bounding Box (x1, y1, x2, y2)": str(d.bbox),
                    }
                    for d in result.detections
                ]
            )
            st.dataframe(
                det_df,
                use_container_width=True,
                hide_index=True,
                column_config={
                    "Confidence": st.column_config.ProgressColumn(
                        "Confidence", min_value=0.0, max_value=1.0, format="%.2f"
                    )
                },
            )
        else:
            st.info("No objects detected above the current confidence threshold.")
        return

    if "webcam_running" not in st.session_state:
        st.session_state["webcam_running"] = False

    ctrl_col1, ctrl_col2 = st.columns([1, 1])
    with ctrl_col1:
        if st.button("▶ Start Webcam", type="primary", use_container_width=True):
            st.session_state["webcam_running"] = True
    with ctrl_col2:
        if st.button("⏹ Stop Webcam", use_container_width=True):
            st.session_state["webcam_running"] = False

    if st.session_state.get("webcam_running", False):
        st.markdown('<span class="live-badge">● LIVE STREAM ACTIVE</span>', unsafe_allow_html=True)

    metrics_placeholder = st.empty()
    frame_placeholder = st.empty()
    detections_placeholder = st.empty()

    if st.session_state.get("webcam_running", False):
        run_webcam_stream(
            yolo_model=yolo_model,
            camera_index=camera_index,
            conf_threshold=conf_threshold,
            iou_threshold=iou_threshold,
            frame_placeholder=frame_placeholder,
            metrics_placeholder=metrics_placeholder,
            detections_placeholder=detections_placeholder,
            stop_flag_key="webcam_running",
        )
    else:
        render_animated_mode_illustration("webcam")


def render_video_detection_page(
    conf_threshold: float,
    iou_threshold: float,
) -> None:
    """Feature C: Video Upload, Frame-by-Frame Detection, and Download."""
    st.subheader("🎬 Video Upload and Detection")
    st.write(
        "Upload an **MP4**, **AVI**, or **MOV** video to run frame-by-frame **YOLOv8n** object detection "
        "and download the annotated output video."
    )

    yolo_model, yolo_err = get_yolo_model()
    if yolo_err or yolo_model is None:
        st.error(yolo_err or "YOLOv8n model is required for video detection.")
        return

    uploaded_video = st.file_uploader(
        "Choose a video file",
        type=["mp4", "avi", "mov"],
        key="video_uploader",
    )

    if uploaded_video is None:
        render_animated_mode_illustration("video")
        return

    c1, c2, c3 = st.columns(3)
    start_clicked = c1.button("▶ Start Processing", type="primary", use_container_width=True)
    pause_label = (
        "⏯ Resume Processing"
        if st.session_state.get("video_processing_paused", False)
        else "⏸ Pause Processing"
    )
    if c2.button(pause_label, use_container_width=True):
        st.session_state["video_processing_paused"] = not st.session_state.get(
            "video_processing_paused", False
        )
    if c3.button("⏹ Stop Processing", use_container_width=True):
        st.session_state["video_processing_active"] = False
        st.session_state["video_processing_paused"] = False

    status_placeholder = st.empty()
    progress_bar = st.progress(0.0)
    frame_placeholder = st.empty()

    if start_clicked:
        st.session_state["video_processing_active"] = True
        st.session_state["video_processing_paused"] = False
        summary = process_uploaded_video(
            uploaded_video=uploaded_video,
            yolo_model=yolo_model,
            conf_threshold=conf_threshold,
            iou_threshold=iou_threshold,
            frame_placeholder=frame_placeholder,
            progress_bar=progress_bar,
            status_placeholder=status_placeholder,
        )
        st.session_state["video_processing_active"] = False
        st.session_state["video_processing_paused"] = False
        if summary is not None:
            st.session_state["last_video_summary"] = summary

    summary = st.session_state.get("last_video_summary")
    if summary is not None:
        st.divider()
        st.markdown("### 📊 Processing Summary")
        m1, m2, m3 = st.columns(3)
        m1.metric("Frames Processed", f"{summary.processed_frames}")
        m2.metric("Resolution", f"{summary.width} × {summary.height}")
        m3.metric("Source FPS", f"{summary.fps:.2f}")

        if summary.detected_counts:
            counts_df = pd.DataFrame(
                [
                    {"Object Class": k, "Frame Detections": v}
                    for k, v in sorted(
                        summary.detected_counts.items(),
                        key=lambda item: item[1],
                        reverse=True,
                    )
                ]
            )
            chart_col, table_col = st.columns([1.2, 1])
            with chart_col:
                st.bar_chart(counts_df.set_index("Object Class"))
            with table_col:
                st.dataframe(counts_df, use_container_width=True, hide_index=True)
        else:
            st.info("No objects were detected in the processed frames.")

        if summary.output_path is not None and Path(summary.output_path).is_file():
            video_bytes = Path(summary.output_path).read_bytes()
            st.video(video_bytes)
            st.download_button(
                label="⬇ Download Processed Video",
                data=video_bytes,
                file_name=Path(summary.output_path).name,
                mime="video/mp4",
                type="primary",
                use_container_width=True,
            )


def main() -> None:
    status = check_artifacts_status()
    section, conf_threshold, iou_threshold, camera_index, snow_enabled = render_sidebar(status)
    render_snowfall_overlay(enabled=snow_enabled)
    render_hero_and_kpis(status, conf_threshold, iou_threshold)
    render_missing_artifacts_notice(status)

    if section == "Image Detection":
        render_image_detection_page(conf_threshold, iou_threshold)
    elif section == "Live Webcam":
        render_webcam_page(conf_threshold, iou_threshold, camera_index)
    elif section == "Video Detection":
        render_video_detection_page(conf_threshold, iou_threshold)


if __name__ == "__main__":
    main()
