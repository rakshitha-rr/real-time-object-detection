"""Streamlit web application for Real-Time Object Detection and Classification System."""

from __future__ import annotations

from pathlib import Path

import io

import pandas as pd
from PIL import Image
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
    render_animated_mode_illustration,
    render_studio_hero_banner,
)
from modules.video_processing import process_uploaded_video
from modules.webcam import run_webcam_stream

st.set_page_config(
    page_title="VisionDetect • Real-Time Object Detection",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Clean editorial web-app template styling (light studio aesthetic)
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

    #MainMenu { visibility: hidden; }
    footer { visibility: hidden; }
    header[data-testid="stHeader"] {
        background: transparent;
        height: 0.4rem;
    }
    section[data-testid="stSidebar"] { display: none; }
    div[data-testid="collapsedControl"] { display: none; }

    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', 'Segoe UI', system-ui, sans-serif;
    }

    .stApp {
        background:
            radial-gradient(circle at 8% 8%, rgba(13, 148, 136, 0.08), transparent 34%),
            radial-gradient(circle at 92% 12%, rgba(79, 70, 229, 0.08), transparent 34%),
            #f8fafc;
        color: #0f172a;
    }

    .block-container {
        max-width: 1200px;
        padding-top: 1.1rem;
        padding-bottom: 2.5rem;
    }

    /* Clean Top Navigation Bar */
    .top-nav {
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding: 0.85rem 1.25rem;
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 14px;
        box-shadow: 0 2px 10px rgba(15, 23, 42, 0.04);
        margin-bottom: 1rem;
    }
    .brand-wrap {
        display: flex;
        align-items: center;
        gap: 0.7rem;
    }
    .brand-mark {
        width: 34px;
        height: 34px;
        border-radius: 9px;
        background: linear-gradient(135deg, #0d9488, #4f46e5);
        color: #ffffff;
        display: flex;
        align-items: center;
        justify-content: center;
        font-weight: 800;
        font-size: 1rem;
    }
    .brand-name {
        font-size: 1.05rem;
        font-weight: 800;
        color: #0f172a;
        letter-spacing: -0.02em;
    }
    .brand-tag {
        font-size: 0.76rem;
        color: #64748b;
    }
    .nav-status {
        display: inline-flex;
        align-items: center;
        gap: 0.4rem;
        padding: 0.3rem 0.75rem;
        border-radius: 999px;
        font-size: 0.78rem;
        font-weight: 700;
        color: #0f766e;
        background: #ccfbf1;
        border: 1px solid #99f6e4;
    }
    .nav-dot {
        width: 7px;
        height: 7px;
        border-radius: 50%;
        background: #0d9488;
    }

    /* Segmented Mode Switcher */
    div[role="radiogroup"] {
        background: #ffffff;
        padding: 0.32rem;
        border-radius: 12px;
        border: 1px solid #e2e8f0;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.03);
        gap: 0.35rem;
    }
    div[role="radiogroup"] label {
        border-radius: 8px !important;
        padding: 0.4rem 0.95rem !important;
        font-weight: 600 !important;
        color: #334155 !important;
    }

    /* Prediction Chips */
    .pred-chip {
        display: inline-block;
        padding: 0.32rem 0.8rem;
        margin: 0.22rem 0.35rem 0.22rem 0;
        border-radius: 999px;
        font-size: 0.84rem;
        font-weight: 600;
        color: #0f766e;
        background: #ccfbf1;
        border: 1px solid #5eead4;
    }

    .live-badge {
        display: inline-flex;
        align-items: center;
        gap: 0.45rem;
        padding: 0.28rem 0.75rem;
        border-radius: 999px;
        font-size: 0.78rem;
        font-weight: 700;
        background: #fee2e2;
        color: #b91c1c;
        border: 1px solid #fecaca;
        margin-bottom: 0.5rem;
    }

    /* Primary Action Buttons */
    div.stButton > button[kind="primary"], div.stDownloadButton > button[kind="primary"] {
        background: linear-gradient(135deg, #0d9488, #4f46e5);
        border: none;
        color: #ffffff;
        font-weight: 600;
        border-radius: 10px;
        box-shadow: 0 4px 12px rgba(13, 148, 136, 0.24);
    }
    div.stButton > button[kind="primary"]:hover, div.stDownloadButton > button[kind="primary"]:hover {
        background: linear-gradient(135deg, #0f766e, #4338ca);
    }

    /* Clean Footer */
    .web-footer {
        margin-top: 2.5rem;
        padding-top: 1rem;
        border-top: 1px solid #e2e8f0;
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


def render_header(status: ArtifactStatus) -> None:
    """Render top navigation bar and editorial split hero."""
    status_label = "Models Ready" if status.all_ready else "Standby Mode"
    st.markdown(
        f"""
        <div class="top-nav">
            <div class="brand-wrap">
                <div class="brand-mark">VD</div>
                <div>
                    <div class="brand-name">VisionDetect</div>
                    <div class="brand-tag">Real-Time Object Detection &amp; Classification</div>
                </div>
            </div>
            <div class="nav-status"><span class="nav-dot"></span>{status_label}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    render_studio_hero_banner()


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


def render_workspace_bar() -> tuple[str, float, float, int]:
    """Render the horizontal mode switcher, confidence slider, and class explorer."""
    nav_col, conf_col, info_col = st.columns([2.2, 1.3, 0.8])
    with nav_col:
        section = st.radio(
            "Workspace Mode",
            options=["Image Analysis", "Live Camera", "Video Processing"],
            horizontal=True,
            label_visibility="collapsed",
        )
    with conf_col:
        conf_threshold = st.slider(
            "Detection Confidence",
            min_value=0.05,
            max_value=0.95,
            value=0.25,
            step=0.05,
        )
    with info_col:
        with st.popover("20 Classes", use_container_width=True):
            st.markdown("**PASCAL VOC 2007 Categories**")
            st.caption(", ".join(VOC_CLASSES))
    return section, conf_threshold, 0.35, 0


def render_image_detection_page(
    conf_threshold: float,
    iou_threshold: float,
) -> None:
    """Feature A: Image Upload, YOLOv8n Detection, and MobileNetV2 Classification."""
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

    m1, m2, m3 = st.columns(3)
    m1.metric("Objects Detected", f"{len(result.detections)}")
    top_conf = max((d.confidence for d in result.detections), default=0.0)
    m2.metric("Peak Confidence", f"{top_conf:.1%}" if result.detections else "—")
    matched_cls = [c for c in result.classifications if c.predicted]
    m3.metric("Matched Classes", f"{len(matched_cls)}")

    col_orig, col_proc = st.columns(2)
    with col_orig:
        st.markdown("**Original Input**")
        st.image(image_rgb, channels="RGB", use_container_width=True)
    with col_proc:
        st.markdown("**Annotated Output**")
        st.image(result.annotated_rgb, channels="RGB", use_container_width=True)
        out_buf = io.BytesIO()
        Image.fromarray(result.annotated_rgb).save(out_buf, format="PNG")
        st.download_button(
            label="Download Annotated Image",
            data=out_buf.getvalue(),
            file_name=f"detected_{Path(uploaded_file.name).stem}.png",
            mime="image/png",
            use_container_width=True,
        )

    st.divider()
    res_col1, res_col2 = st.columns(2)

    with res_col1:
        st.markdown("#### Object Detection (YOLOv8n)")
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
        st.markdown("#### Image Classification (MobileNetV2)")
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
            tab_tbl, tab_chart = st.tabs(["Scores Table", "Probability Chart"])
            with tab_tbl:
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
            with tab_chart:
                chart_df = cls_df[["Class", "Probability", "Threshold"]].set_index("Class")
                st.bar_chart(chart_df)


def render_webcam_page(
    conf_threshold: float,
    iou_threshold: float,
    camera_index: int,
) -> None:
    """Feature B: Live Webcam Detection (Browser Camera for Cloud + OpenCV for Localhost)."""
    yolo_model, yolo_err = get_yolo_model()
    if yolo_err or yolo_model is None:
        st.error(yolo_err or "YOLOv8n model is required for live webcam detection.")
        return

    cam_mode = st.radio(
        "Camera Source",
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
        if st.button("Start Webcam", type="primary", use_container_width=True):
            st.session_state["webcam_running"] = True
    with ctrl_col2:
        if st.button("Stop Webcam", use_container_width=True):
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
    start_clicked = c1.button("Start Processing", type="primary", use_container_width=True)
    pause_label = (
        "Resume Processing"
        if st.session_state.get("video_processing_paused", False)
        else "Pause Processing"
    )
    if c2.button(pause_label, use_container_width=True):
        st.session_state["video_processing_paused"] = not st.session_state.get(
            "video_processing_paused", False
        )
    if c3.button("Stop Processing", use_container_width=True):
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
        st.markdown("#### Processing Summary")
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
                label="Download Processed Video",
                data=video_bytes,
                file_name=Path(summary.output_path).name,
                mime="video/mp4",
                type="primary",
                use_container_width=True,
            )


def main() -> None:
    status = check_artifacts_status()
    render_header(status)
    render_missing_artifacts_notice(status)

    section, conf_threshold, iou_threshold, camera_index = render_workspace_bar()

    st.divider()
    if section == "Image Analysis":
        render_image_detection_page(conf_threshold, iou_threshold)
    elif section == "Live Camera":
        render_webcam_page(conf_threshold, iou_threshold, camera_index)
    elif section == "Video Processing":
        render_video_detection_page(conf_threshold, iou_threshold)

    st.divider()
    with st.expander("Explore Supported Classes & Model Benchmarks", expanded=False):
        tab_cls, tab_perf = st.tabs(["20 PASCAL VOC Categories", "Evaluation Benchmarks"])
        with tab_cls:
            groups = {
                "Vehicles": ["aeroplane", "bicycle", "boat", "bus", "car", "motorbike", "train"],
                "Animals": ["bird", "cat", "cow", "dog", "horse", "sheep"],
                "Indoor & Objects": ["bottle", "chair", "diningtable", "pottedplant", "sofa", "tvmonitor"],
                "People": ["person"],
            }
            for grp_name, grp_items in groups.items():
                chips = "".join(f'<span class="pred-chip">{item}</span>' for item in grp_items)
                st.markdown(f"**{grp_name}**<br>{chips}", unsafe_allow_html=True)
        with tab_perf:
            b1, b2, b3, b4 = st.columns(4)
            b1.metric("YOLOv8n mAP@50", "70.50%")
            b2.metric("YOLOv8n Precision", "73.77%")
            b3.metric("MobileNetV2 Micro F1", "62.28%")
            b4.metric("MobileNetV2 Micro Recall", "63.68%")

    st.markdown(
        """
        <div class="web-footer">
            <span>VisionDetect • Real-Time Object Detection &amp; Classification System</span>
            <span>YOLOv8n + MobileNetV2 • PASCAL VOC 2007</span>
        </div>
        """,
        unsafe_allow_html=True,
    )


if __name__ == "__main__":
    main()
