"""Streamlit web application for Real-Time Object Detection and Classification System."""

from __future__ import annotations

import io
from pathlib import Path

import pandas as pd
import streamlit as st
from PIL import Image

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
    render_editorial_hero,
    render_floating_guide_mascot,
)
from modules.video_processing import process_uploaded_video
from modules.webcam import run_webcam_stream

st.set_page_config(
    page_title="VisionDetect • Real-Time Object Detection",
    page_icon="✳",
    layout="wide",
    initial_sidebar_state="collapsed",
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


def inject_theme_css(theme_mode: str) -> None:
    """Inject editorial CSS supporting Heat (crimson/ember) and Chill (icy blue) modes."""
    is_heat = theme_mode == "Heat"
    accent = "#F04E37" if is_heat else "#38BDF8"
    accent_2 = "#FF7A59" if is_heat else "#818CF8"
    glow = "rgba(240, 78, 55, 0.14)" if is_heat else "rgba(56, 189, 248, 0.14)"
    bg = "#0D0A0B" if is_heat else "#090F1A"

    st.markdown(
        f"""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

        #MainMenu {{ visibility: hidden; }}
        footer {{ visibility: hidden; }}
        header[data-testid="stHeader"] {{ background: transparent; height: 0.4rem; }}
        section[data-testid="stSidebar"] {{ display: none; }}
        div[data-testid="collapsedControl"] {{ display: none; }}

        html, body, [class*="css"] {{
            font-family: 'Plus Jakarta Sans', system-ui, sans-serif;
        }}
        .stApp {{
            background:
                radial-gradient(circle at 18% 8%, {glow}, transparent 40%),
                radial-gradient(circle at 82% 14%, {glow}, transparent 40%),
                {bg};
            color: #FFFFFF;
        }}
        .block-container {{
            max-width: 1180px;
            padding-top: 1rem;
            padding-bottom: 2.5rem;
        }}

        /* Floating Top Utility Bar */
        .utility-bar {{
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 0.65rem 1.15rem;
            background: rgba(255, 255, 255, 0.05);
            border: 1px solid rgba(255, 255, 255, 0.12);
            border-radius: 999px;
            backdrop-filter: blur(12px);
            margin-bottom: 0.9rem;
        }}
        .u-brand {{
            font-weight: 800;
            font-size: 0.95rem;
            color: #FFFFFF;
            letter-spacing: -0.01em;
        }}
        .u-brand span {{
            font-family: 'Instrument Serif', Georgia, serif;
            font-style: italic;
            color: {accent_2};
            font-size: 1.15rem;
            font-weight: 400;
        }}
        .u-status {{
            display: inline-flex;
            align-items: center;
            gap: 0.4rem;
            padding: 0.25rem 0.75rem;
            border-radius: 999px;
            font-size: 0.76rem;
            font-weight: 700;
            color: #FFFFFF;
            background: rgba(255, 255, 255, 0.08);
            border: 1px solid {accent};
        }}
        .u-dot {{
            width: 7px;
            height: 7px;
            border-radius: 50%;
            background: {accent};
            box-shadow: 0 0 8px {accent};
        }}

        /* Pill Mode Switcher */
        div[role="radiogroup"] {{
            background: rgba(255, 255, 255, 0.05);
            padding: 0.3rem;
            border-radius: 999px;
            border: 1px solid rgba(255, 255, 255, 0.14);
            gap: 0.3rem;
        }}
        div[role="radiogroup"] label {{
            border-radius: 999px !important;
            padding: 0.38rem 0.95rem !important;
            font-weight: 600 !important;
        }}

        .pred-chip {{
            display: inline-block;
            padding: 0.32rem 0.82rem;
            margin: 0.22rem 0.35rem 0.22rem 0;
            border-radius: 999px;
            font-size: 0.84rem;
            font-weight: 600;
            color: #FFFFFF;
            background: rgba(255, 255, 255, 0.08);
            border: 1px solid {accent};
        }}

        .live-badge {{
            display: inline-flex;
            align-items: center;
            gap: 0.45rem;
            padding: 0.28rem 0.8rem;
            border-radius: 999px;
            font-size: 0.78rem;
            font-weight: 700;
            background: rgba(240, 78, 55, 0.2);
            color: #FCA5A5;
            border: 1px solid #F04E37;
            margin-bottom: 0.5rem;
        }}

        div.stButton > button[kind="primary"], div.stDownloadButton > button[kind="primary"] {{
            background: linear-gradient(135deg, {accent}, {accent_2});
            border: none;
            color: #FFFFFF;
            font-weight: 700;
            border-radius: 999px;
            box-shadow: 0 6px 18px {glow};
        }}

        .web-footer {{
            margin-top: 2.5rem;
            padding-top: 1rem;
            border-top: 1px solid rgba(255, 255, 255, 0.12);
            display: flex;
            justify-content: space-between;
            color: rgba(255, 255, 255, 0.55);
            font-size: 0.8rem;
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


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


def render_image_detection_page(
    conf_threshold: float,
    iou_threshold: float,
    theme_mode: str,
) -> None:
    """Feature A: Image Upload, YOLOv8n Detection, and MobileNetV2 Classification."""
    uploaded_file = st.file_uploader(
        "Upload an image (JPG, JPEG, PNG)",
        type=["jpg", "jpeg", "png"],
        key="image_uploader",
    )

    if uploaded_file is None:
        render_animated_mode_illustration("image", theme_mode)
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

    # Pop-up spotlight for the top applicable classification row
    detected_labels = {d.label.lower() for d in result.detections}
    if matched_cls:
        best = matched_cls[0]
        confirmed_by_yolo = best.label.lower() in detected_labels
        if confirmed_by_yolo:
            st.session_state["guide_message"] = (
                f"Confirmed match: <b>{best.label}</b> ({best.probability:.1%}) detected by both YOLOv8n and MobileNetV2!"
            )
            st.toast(f"Confirmed Match: {best.label} ({best.probability:.1%})", icon="🎯")
            badge_text = "✅ Confirmed by YOLOv8n + MobileNetV2"
            border_color = "#34D399"
        else:
            st.session_state["guide_message"] = (
                f"Classifier matched <b>{best.label}</b>, but YOLOv8n found no matching box. "
                "If this isn't one of the 20 VOC categories (e.g., food/fruits), it may be out-of-domain."
            )
            badge_text = "⚠️ Classifier-Only Match (Not localized by YOLOv8n — may be outside the 20 VOC classes)"
            border_color = "#FBBF24"

        st.markdown(
            f"""
            <div style="padding:14px 18px;border-radius:14px;margin:10px 0 14px 0;
                        background:linear-gradient(135deg, rgba(16,185,129,0.16), rgba(56,189,248,0.12));
                        border:1px solid {border_color};box-shadow:0 8px 24px rgba(0,0,0,0.22);">
                <div style="font-size:11px;font-weight:800;letter-spacing:0.07em;text-transform:uppercase;color:{border_color};">
                    ✦ Applicable Classification Spotlight (Top Match)
                </div>
                <div style="display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:12px;margin-top:6px;">
                    <div style="font-size:1.35rem;font-weight:800;color:#FFFFFF;">
                        {best.label.upper()}
                    </div>
                    <div style="display:flex;gap:18px;font-size:0.9rem;color:#E2E8F0;">
                        <span>Probability: <strong style="color:#6EE7B7;">{best.probability:.2%}</strong></span>
                        <span>Threshold: <strong>{best.threshold:.2f}</strong></span>
                        <span><strong>{badge_text}</strong></span>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    elif result.classifications:
        st.session_state["guide_message"] = (
            "Analysis complete! No class crossed its optimized threshold."
        )

    if not result.detections and matched_cls:
        st.warning(
            "**Out-of-Domain Notice:** YOLOv8n detected **0 objects** from the 20 supported PASCAL VOC 2007 "
            "categories (`person`, `car`, `dog`, `bird`, `bottle`, `chair`, etc.). "
            "If you uploaded an object outside those 20 classes (such as a **tomato**, food, or unsupported item), "
            "MobileNetV2 may assign the closest visual VOC label."
        )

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
                st.bar_chart(cls_df[["Class", "Probability", "Threshold"]].set_index("Class"))


def render_webcam_page(
    conf_threshold: float,
    iou_threshold: float,
    camera_index: int,
    theme_mode: str,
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
            render_animated_mode_illustration("webcam", theme_mode)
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
        render_animated_mode_illustration("webcam", theme_mode)


def render_video_detection_page(
    conf_threshold: float,
    iou_threshold: float,
    theme_mode: str,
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
        render_animated_mode_illustration("video", theme_mode)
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

    # Top Utility Bar with (Heat) <-> (Chill) Theme Toggle
    u1, u2 = st.columns([3, 1.3])
    with u1:
        status_label = "Models Ready" if status.all_ready else "Standby Mode"
        st.markdown(
            f"""
            <div class="utility-bar">
                <div class="u-brand">VisionDetect <span>✳ Studio</span></div>
                <div class="u-status"><span class="u-dot"></span>{status_label}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with u2:
        theme_choice = st.radio(
            "Theme Mood",
            options=["🔥 Heat", "❄️ Chill"],
            horizontal=True,
            label_visibility="collapsed",
        )
    theme_mode = "Heat" if "Heat" in theme_choice else "Chill"

    inject_theme_css(theme_mode)
    render_editorial_hero(theme_mode)
    render_missing_artifacts_notice(status)

    # Workspace Mode & Controls
    nav_col, conf_col = st.columns([2.2, 1.3])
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

    st.divider()
    if section == "Image Analysis":
        st.session_state.setdefault("guide_message", "Upload a JPG or PNG image above to detect objects and highlight the best matching class!")
        render_image_detection_page(conf_threshold, 0.35, theme_mode)
    elif section == "Live Camera":
        st.session_state["guide_message"] = "Allow camera access in Browser Camera mode, or use Local OpenCV Stream on your PC."
        render_webcam_page(conf_threshold, 0.35, 0, theme_mode)
    elif section == "Video Processing":
        st.session_state["guide_message"] = "Upload an MP4/AVI/MOV clip and click Start Processing to annotate every frame."
        render_video_detection_page(conf_threshold, 0.35, theme_mode)

    render_floating_guide_mascot(
        section=section,
        guide_message=st.session_state.get("guide_message", "Select a mode to get started!"),
        theme_mode=theme_mode,
    )

    st.divider()
    with st.expander("( Explore ) 20 PASCAL VOC Categories & Model Benchmarks", expanded=False):
        tab_cls, tab_perf = st.tabs(["20 Object Classes", "Evaluation Benchmarks"])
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
            <span>( VisionDetect ✳ Studio ) — Real-Time Object Detection &amp; Classification</span>
            <span>YOLOv8n + MobileNetV2 • PASCAL VOC 2007</span>
        </div>
        """,
        unsafe_allow_html=True,
    )


if __name__ == "__main__":
    main()
