"""Streamlit web application for Real-Time Object Detection and Classification System."""

from __future__ import annotations

from pathlib import Path

import pandas as pd
import streamlit as st

from modules.image_processing import analyze_image, decode_uploaded_image
from modules.model_loader import (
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
    page_title="VisionDetect AI • Real-Time Object Detection",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Real web-app SaaS template styling (hides default Streamlit chrome & sidebar clutter)
st.markdown(
    """
    <style>
    /* Hide default Streamlit menu, footer, and sidebar toggle for a real web-app feel */
    #MainMenu { visibility: hidden; }
    footer { visibility: hidden; }
    header[data-testid="stHeader"] {
        background: transparent;
        height: 0.5rem;
    }
    section[data-testid="stSidebar"] { display: none; }
    div[data-testid="collapsedControl"] { display: none; }

    .stApp {
        background:
            radial-gradient(circle at 12% 10%, rgba(56, 189, 248, 0.12), transparent 36%),
            radial-gradient(circle at 88% 14%, rgba(129, 140, 248, 0.12), transparent 36%),
            radial-gradient(circle at 50% 90%, rgba(16, 185, 129, 0.08), transparent 42%),
            #090e1a;
    }

    .block-container {
        max-width: 1240px;
        padding-top: 1.25rem;
        padding-bottom: 2.5rem;
    }

    /* Top Web Navbar */
    .web-navbar {
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding: 0.85rem 1.35rem;
        border-radius: 14px;
        background: rgba(15, 23, 42, 0.82);
        backdrop-filter: blur(14px);
        border: 1px solid rgba(148, 163, 184, 0.18);
        box-shadow: 0 8px 28px rgba(2, 6, 23, 0.45);
        margin-bottom: 1.15rem;
    }
    .nav-brand {
        display: flex;
        align-items: center;
        gap: 0.75rem;
    }
    .nav-logo {
        width: 38px;
        height: 38px;
        border-radius: 10px;
        background: linear-gradient(135deg, #0284c7, #6366f1);
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.2rem;
        box-shadow: 0 4px 14px rgba(56, 189, 248, 0.35);
    }
    .nav-title {
        font-size: 1.08rem;
        font-weight: 800;
        color: #f8fafc;
        letter-spacing: -0.01em;
    }
    .nav-sub {
        font-size: 0.76rem;
        color: #94a3b8;
    }
    .nav-pills {
        display: flex;
        align-items: center;
        gap: 0.6rem;
    }
    .status-online {
        display: inline-flex;
        align-items: center;
        gap: 0.4rem;
        padding: 0.32rem 0.8rem;
        border-radius: 999px;
        font-size: 0.78rem;
        font-weight: 700;
        color: #6ee7b7;
        background: rgba(16, 185, 129, 0.14);
        border: 1px solid rgba(52, 211, 153, 0.38);
    }
    .status-dot {
        width: 7px;
        height: 7px;
        border-radius: 50%;
        background: #34d399;
        box-shadow: 0 0 8px #34d399;
    }

    /* KPI Grid */
    .kpi-card {
        background: rgba(15, 23, 42, 0.76);
        backdrop-filter: blur(12px);
        border: 1px solid rgba(148, 163, 184, 0.16);
        border-radius: 14px;
        padding: 1rem 1.15rem;
        box-shadow: 0 6px 20px rgba(2, 6, 23, 0.35);
        transition: transform 0.2s ease, border-color 0.2s ease;
    }
    .kpi-card:hover {
        transform: translateY(-2px);
        border-color: rgba(56, 189, 248, 0.45);
    }
    .kpi-label {
        font-size: 0.73rem;
        text-transform: uppercase;
        letter-spacing: 0.07em;
        color: #94a3b8;
        font-weight: 700;
    }
    .kpi-value {
        font-size: 1.3rem;
        font-weight: 800;
        color: #f8fafc;
        margin-top: 0.2rem;
    }
    .kpi-sub {
        font-size: 0.8rem;
        color: #38bdf8;
        margin-top: 0.15rem;
    }

    /* Glass Workspace Panel */
    .toolbar-panel {
        background: rgba(15, 23, 42, 0.72);
        border: 1px solid rgba(148, 163, 184, 0.18);
        border-radius: 14px;
        padding: 0.75rem 1.1rem;
        margin: 0.6rem 0 1rem 0;
    }

    /* Styled Navigation Tabs */
    div[role="radiogroup"] {
        background: rgba(15, 23, 42, 0.8);
        padding: 0.35rem;
        border-radius: 12px;
        border: 1px solid rgba(148, 163, 184, 0.18);
        gap: 0.4rem;
    }
    div[role="radiogroup"] label {
        border-radius: 9px !important;
        padding: 0.45rem 1rem !important;
        font-weight: 600 !important;
    }

    /* Prediction Chips */
    .pred-chip {
        display: inline-block;
        padding: 0.34rem 0.82rem;
        margin: 0.25rem 0.38rem 0.25rem 0;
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
        padding: 0.3rem 0.8rem;
        border-radius: 999px;
        font-size: 0.8rem;
        font-weight: 700;
        background: rgba(239, 68, 68, 0.18);
        color: #fca5a5;
        border: 1px solid rgba(239, 68, 68, 0.45);
        margin-bottom: 0.5rem;
    }

    /* Primary Buttons */
    div.stButton > button[kind="primary"], div.stDownloadButton > button[kind="primary"] {
        background: linear-gradient(135deg, #0284c7, #6366f1);
        border: none;
        color: #ffffff;
        font-weight: 600;
        border-radius: 10px;
        box-shadow: 0 4px 14px rgba(56, 189, 248, 0.3);
    }
    div.stButton > button[kind="primary"]:hover, div.stDownloadButton > button[kind="primary"]:hover {
        background: linear-gradient(135deg, #0ea5e9, #818cf8);
        box-shadow: 0 6px 20px rgba(56, 189, 248, 0.45);
    }

    /* Footer */
    .web-footer {
        margin-top: 2.5rem;
        padding-top: 1rem;
        border-top: 1px solid rgba(148, 163, 184, 0.16);
        display: flex;
        justify-content: space-between;
        color: #64748b;
        font-size: 0.82rem;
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


def render_navbar_and_hero(status: ArtifactStatus) -> None:
    """Render top SaaS web navbar, animated hero banner, and KPI strip."""
    status_label = "Models Online" if status.all_ready else "Standby Mode"
    st.markdown(
        f"""
        <div class="web-navbar">
            <div class="nav-brand">
                <div class="nav-logo">🎯</div>
                <div>
                    <div class="nav-title">VisionDetect AI</div>
                    <div class="nav-sub">Real-Time Object Detection &amp; Classification Platform</div>
                </div>
            </div>
            <div class="nav-pills">
                <span class="status-online"><span class="status-dot"></span>{status_label}</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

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
            """
            <div class="kpi-card">
                <div class="kpi-label">Dataset Scope</div>
                <div class="kpi-value">20 Categories</div>
                <div class="kpi-sub">PASCAL VOC 2007 Benchmark</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with k4:
        st.markdown(
            """
            <div class="kpi-card">
                <div class="kpi-label">Thresholding</div>
                <div class="kpi-value">Class-Tuned</div>
                <div class="kpi-sub">20 Validation-Optimized Cutoffs</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    st.markdown("<div style='height: 0.75rem;'></div>", unsafe_allow_html=True)


def render_missing_artifacts_notice(status: ArtifactStatus) -> None:
    """Display a clear notice if any model or pipeline file is missing."""
    missing = status.missing_files()
    if not missing:
        return
    with st.expander("Missing Model or Pipeline Files (Action Required)", expanded=True):
        st.warning(
            "Some required files from `Member5_Final_Deliverables` are not present in the workspace yet:"
        )
        for item in missing:
            st.markdown(f"- `{item}`")


def render_top_controls() -> tuple[str, float, float, int, bool]:
    """Render the horizontal web-app mode switcher and compact control bar."""
    nav_col, ctrl_col1, ctrl_col2, ctrl_col3 = st.columns([2.4, 1.5, 0.9, 0.7])
    with nav_col:
        section = st.radio(
            "Workspace Mode",
            options=["🖼️ Image Detection", "📹 Live Webcam", "🎬 Video Detection"],
            horizontal=True,
            label_visibility="collapsed",
        )
    with ctrl_col1:
        conf_threshold = st.slider(
            "Detection Confidence",
            min_value=0.05,
            max_value=0.95,
            value=0.25,
            step=0.05,
        )
    with ctrl_col2:
        snow_enabled = st.toggle("Snowfall ❄️", value=True)
    with ctrl_col3:
        if st.button("Celebrate 🎉", use_container_width=True):
            st.snow()

    return section, conf_threshold, 0.35, 0, snow_enabled


def render_image_detection_page(
    conf_threshold: float,
    iou_threshold: float,
) -> None:
    """Feature A: Image Upload, YOLOv8n Detection, and MobileNetV2 Classification."""
    st.markdown("### 🖼️ Image Upload & Analysis")
    st.caption(
        "Upload a JPG, JPEG, or PNG image for YOLOv8n bounding-box detection and MobileNetV2 classification."
    )

    uploaded_file = st.file_uploader(
        "Upload an image (JPG, JPEG, PNG)",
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

    with st.spinner("Running YOLOv8n & MobileNetV2 inference..."):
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
        st.markdown("#### 📦 Object Detection (YOLOv8n)")
        if yolo_model is None:
            st.info("YOLOv8n model not loaded.")
        elif not result.detections:
            st.info(
                f"No objects detected above confidence {conf_threshold:.2f}. "
                "Try lowering Detection Confidence above."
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
                        "Confidence", min_value=0.0, max_value=1.0, format="%.2f"
                    )
                },
            )

    with res_col2:
        st.markdown("#### 🏷️ Image Classification (MobileNetV2)")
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
                        "Probability", min_value=0.0, max_value=1.0, format="%.2f"
                    )
                },
            )


def render_webcam_page(
    conf_threshold: float,
    iou_threshold: float,
    camera_index: int,
) -> None:
    """Feature B: Live Webcam Detection (Browser Camera for Cloud + OpenCV for Localhost)."""
    st.markdown("### 📹 Live Webcam Detection")
    st.caption(
        "Use Browser Camera on Streamlit Cloud / mobile, or Local OpenCV Stream when running locally."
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
    st.markdown("### 🎬 Video Upload & Detection")
    st.caption(
        "Upload an MP4, AVI, or MOV video to run frame-by-frame YOLOv8n detection and export the annotated MP4."
    )

    yolo_model, yolo_err = get_yolo_model()
    if yolo_err or yolo_model is None:
        st.error(yolo_err or "YOLOv8n model is required for video detection.")
        return

    uploaded_video = st.file_uploader(
        "Upload a video file (MP4, AVI, MOV)",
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
        st.markdown("#### 📊 Processing Summary")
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
    render_navbar_and_hero(status)
    render_missing_artifacts_notice(status)

    section, conf_threshold, iou_threshold, camera_index, snow_enabled = render_top_controls()
    render_snowfall_overlay(enabled=snow_enabled)

    st.divider()
    if section == "🖼️ Image Detection":
        render_image_detection_page(conf_threshold, iou_threshold)
    elif section == "📹 Live Webcam":
        render_webcam_page(conf_threshold, iou_threshold, camera_index)
    elif section == "🎬 Video Detection":
        render_video_detection_page(conf_threshold, iou_threshold)

    st.markdown(
        """
        <div class="web-footer">
            <span>VisionDetect AI • Real-Time Object Detection &amp; Classification System</span>
            <span>YOLOv8n + MobileNetV2 • PASCAL VOC 2007</span>
        </div>
        """,
        unsafe_allow_html=True,
    )


if __name__ == "__main__":
    main()
