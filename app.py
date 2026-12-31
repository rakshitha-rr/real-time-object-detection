"""Streamlit web application for AuraLens: Real-Time Object Detection and Classification."""

from __future__ import annotations

import io
import re
from pathlib import Path

import pandas as pd
import streamlit as st
from PIL import Image

from modules.image_processing import analyze_image, decode_uploaded_image
from modules.model_loader import (
    ArtifactStatus,
    check_artifacts_status,
    load_mobilenet_model,
    load_prediction_pipeline,
    load_thresholds,
    load_yolo_model,
)
from modules.qa_assistant import QUICK_QUESTIONS, answer_project_question
from modules.ui_components import (
    render_animated_mode_illustration,
    render_editorial_hero,
    render_roaming_character,
)
from modules.video_processing import process_uploaded_video
from modules.webcam import run_webcam_stream

st.set_page_config(
    page_title="AuraLens • Real-Time Object Detection",
    page_icon="✳",
    layout="wide",
    initial_sidebar_state="expanded",
)

EMAIL_REGEX = re.compile(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$")

# Soft blush-cream editorial theme CSS
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

    #MainMenu { visibility: hidden; }
    footer { visibility: hidden; }
    header[data-testid="stHeader"] { background: transparent; height: 0.4rem; }

    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', system-ui, sans-serif;
    }
    .stApp {
        background:
            radial-gradient(circle at 12% 10%, rgba(232, 93, 74, 0.08), transparent 36%),
            radial-gradient(circle at 88% 15%, rgba(167, 139, 250, 0.08), transparent 36%),
            #FFF4F2;
        color: #1E1B1E;
    }
    section[data-testid="stSidebar"] {
        background: #FFF9F8;
        border-right: 1px solid #F3D5D0;
    }
    .block-container {
        max-width: 1140px;
        padding-top: 1.1rem;
        padding-bottom: 2.5rem;
    }

    /* Account Top Bar */
    .account-bar {
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding: 0.65rem 1.1rem;
        background: #FFFFFF;
        border: 1px solid #F2CFC9;
        border-radius: 999px;
        box-shadow: 0 4px 14px rgba(232, 93, 74, 0.06);
        margin-bottom: 0.85rem;
    }
    .acct-brand {
        font-weight: 800;
        font-size: 1rem;
        color: #1E1B1E;
    }
    .acct-brand span {
        font-family: 'Instrument Serif', Georgia, serif;
        font-style: italic;
        color: #D9483B;
        font-size: 1.2rem;
        font-weight: 400;
    }
    .acct-pill {
        display: inline-flex;
        align-items: center;
        gap: 0.45rem;
        padding: 0.25rem 0.78rem;
        border-radius: 999px;
        font-size: 0.8rem;
        font-weight: 600;
        color: #9F2D20;
        background: #FFE8E4;
        border: 1px solid #F5C2BA;
    }

    /* Soft Pill Navigation */
    div[role="radiogroup"] {
        background: #FFFFFF;
        padding: 0.32rem;
        border-radius: 999px;
        border: 1px solid #F2CFC9;
        box-shadow: 0 4px 12px rgba(232, 93, 74, 0.06);
        gap: 0.3rem;
    }
    div[role="radiogroup"] label {
        border-radius: 999px !important;
        padding: 0.38rem 0.95rem !important;
        font-weight: 600 !important;
        color: #3D3335 !important;
    }

    .cat-chip {
        display: inline-block;
        padding: 0.22rem 0.62rem;
        margin: 0.16rem 0.22rem 0.16rem 0;
        border-radius: 999px;
        font-size: 0.78rem;
        font-weight: 600;
        color: #9F2D20;
        background: #FFE8E4;
        border: 1px solid #F5C2BA;
    }

    .pred-chip {
        display: inline-block;
        padding: 0.32rem 0.82rem;
        margin: 0.22rem 0.35rem 0.22rem 0;
        border-radius: 999px;
        font-size: 0.84rem;
        font-weight: 600;
        color: #065F46;
        background: #D1FAE5;
        border: 1px solid #6EE7B7;
    }

    .live-badge {
        display: inline-flex;
        align-items: center;
        gap: 0.45rem;
        padding: 0.28rem 0.8rem;
        border-radius: 999px;
        font-size: 0.78rem;
        font-weight: 700;
        background: #FEE2E2;
        color: #B91C1C;
        border: 1px solid #FCA5A5;
        margin-bottom: 0.5rem;
    }

    div.stButton > button[kind="primary"], div.stDownloadButton > button[kind="primary"] {
        background: linear-gradient(135deg, #E85D4A, #F2846B);
        border: none;
        color: #FFFFFF;
        font-weight: 700;
        border-radius: 999px;
        box-shadow: 0 6px 16px rgba(232, 93, 74, 0.25);
    }

    .web-footer {
        margin-top: 2.5rem;
        padding-top: 1rem;
        border-top: 1px solid #F2CFC9;
        display: flex;
        justify-content: space-between;
        color: #7D6B6E;
        font-size: 0.8rem;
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


def _is_oauth_configured(provider: str) -> bool:
    """Check whether Streamlit native [auth] OAuth credentials are configured for provider."""
    try:
        auth_sec = st.secrets.get("auth", {})
        return provider.lower() in auth_sec
    except Exception:
        return False


def render_login_page() -> None:
    """Render a dedicated soft-editorial login page with real OAuth + Email fallback."""
    st.markdown(
        """
        <div style="max-width:460px;margin:2.2rem auto 1rem auto;padding:2rem 2.2rem;
                    background:#FFFFFF;border:1px solid #F2CFC9;border-radius:24px;
                    box-shadow:0 18px 40px rgba(232,93,74,0.10);text-align:center;">
            <div style="font-size:11px;font-weight:700;letter-spacing:0.08em;text-transform:uppercase;color:#D9483B;">
                ( Welcome to AuraLens ✳ Studio )
            </div>
            <h1 style="font-family:'Instrument Serif',Georgia,serif;font-style:italic;font-size:2.6rem;
                       font-weight:400;color:#1E1B1E;margin:0.4rem 0 0.3rem 0;">
                Sign in to continue
            </h1>
            <p style="font-size:0.9rem;color:#6B5B5E;margin-bottom:0;">
                Choose a sign-in method to access real-time object detection &amp; classification.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    _, center_col, _ = st.columns([1, 1.5, 1])
    with center_col:
        p1, p2, p3 = st.columns(3)
        if p1.button("Google", use_container_width=True):
            if _is_oauth_configured("google") and hasattr(st, "login"):
                st.login("google")
            else:
                st.session_state["oauth_setup_notice"] = "Google"
        if p2.button("Microsoft", use_container_width=True):
            if _is_oauth_configured("microsoft") and hasattr(st, "login"):
                st.login("microsoft")
            else:
                st.session_state["oauth_setup_notice"] = "Microsoft"
        if p3.button("GitHub", use_container_width=True):
            if _is_oauth_configured("github") and hasattr(st, "login"):
                st.login("github")
            else:
                st.session_state["oauth_setup_notice"] = "GitHub"

        notice_provider = st.session_state.get("oauth_setup_notice")
        if notice_provider:
            st.warning(
                f"**{notice_provider} OAuth is not configured in Streamlit Secrets yet.** "
                "Add `[auth.{prov}]` credentials in Streamlit Cloud → App Settings → Secrets "
                "for 1-click redirect login, or sign in with Email & Password below.".format(
                    prov=notice_provider.lower()
                )
            )

        st.markdown(
            "<div style='text-align:center;color:#9A8488;font-size:0.8rem;margin:0.85rem 0;'>— or sign in with email &amp; password —</div>",
            unsafe_allow_html=True,
        )

        with st.form("manual_login_form", clear_on_submit=False):
            email_in = st.text_input("Email Address", placeholder="you@example.com")
            password_in = st.text_input("Password", type="password", placeholder="••••••••")
            submitted = st.form_submit_button("Sign In", type="primary", use_container_width=True)
            if submitted:
                clean_email = email_in.strip()
                if not EMAIL_REGEX.match(clean_email):
                    st.error("Please enter a valid email address (e.g., name@gmail.com).")
                elif len(password_in) < 6:
                    st.error("Password must be at least 6 characters.")
                else:
                    derived_name = clean_email.split("@")[0].replace(".", " ").title()
                    st.session_state["user_name"] = derived_name
                    st.session_state["user_email"] = clean_email
                    st.session_state["auth_provider"] = "Email"
                    st.session_state.pop("oauth_setup_notice", None)
                    st.rerun()


def handle_account_and_celebration() -> tuple[str | None, str | None]:
    """Manage OAuth / session sign-in state and trigger celebration shower when Mochi is touched."""
    # Check native Streamlit OAuth user first
    try:
        if getattr(st, "user", None) is not None and getattr(st.user, "is_logged_in", False):
            st.session_state["user_name"] = getattr(st.user, "name", None) or "User"
            st.session_state["user_email"] = getattr(st.user, "email", None) or ""
            st.session_state["auth_provider"] = "OAuth"
    except Exception:
        pass

    if "user_name" not in st.session_state and "uname" in st.query_params:
        st.session_state["user_name"] = st.query_params["uname"]
    if "user_email" not in st.session_state and "uemail" in st.query_params:
        st.session_state["user_email"] = st.query_params["uemail"]

    if st.query_params.get("celebrate") == "1":
        st.balloons()
        st.snow()
        st.toast("Yay! Mochi sent a celebration shower! 🎉", icon="✨")
        st.query_params.clear()

    user_name = st.session_state.get("user_name")
    user_email = st.session_state.get("user_email")
    if not user_name:
        return None, None

    top_l, top_r = st.columns([3.2, 0.8])
    with top_l:
        provider = st.session_state.get("auth_provider", "Account")
        acct_label = f"👤 {user_name} ({user_email}) • {provider}"
        st.markdown(
            f"""
            <div class="account-bar">
                <div class="acct-brand">AuraLens <span>✳ Studio</span></div>
                <div class="acct-pill">{acct_label}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with top_r:
        if st.button("Sign Out", use_container_width=True):
            is_oauth = st.session_state.get("auth_provider") == "OAuth"
            for key in ("user_name", "user_email", "auth_provider", "oauth_setup_notice"):
                st.session_state.pop(key, None)
            if is_oauth and hasattr(st, "logout"):
                st.logout()
            else:
                st.rerun()

    return user_name, user_email


def render_categories_sidebar(user_name: str | None, user_email: str | None) -> None:
    """Render account card and the 20 supported PASCAL VOC 2007 categories in the sidebar."""
    if user_name:
        st.sidebar.success(f"Signed in as **{user_name}**\n\n`{user_email}`")
    else:
        st.sidebar.info("Sign in at the top right to personalize **Mochi**!")

    st.sidebar.markdown("### 🏷️ Supported Categories")
    st.sidebar.caption("20 PASCAL VOC 2007 object classes")

    groups = {
        "Vehicles": ["aeroplane", "bicycle", "boat", "bus", "car", "motorbike", "train"],
        "Animals": ["bird", "cat", "cow", "dog", "horse", "sheep"],
        "Indoor & Objects": ["bottle", "chair", "diningtable", "pottedplant", "sofa", "tvmonitor"],
        "People": ["person"],
    }
    for grp_name, grp_items in groups.items():
        chips = "".join(f'<span class="cat-chip">{item}</span>' for item in grp_items)
        st.sidebar.markdown(f"**{grp_name}**<br>{chips}", unsafe_allow_html=True)

    st.sidebar.divider()
    st.sidebar.markdown("### 📊 Model Benchmarks")
    st.sidebar.caption("YOLOv8n mAP@50: **70.50%**")
    st.sidebar.caption("MobileNetV2 Micro F1: **62.28%**")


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

    # Pop-up spotlight for the top applicable classification row
    detected_labels = {d.label.lower() for d in result.detections}
    if matched_cls:
        best = matched_cls[0]
        confirmed_by_yolo = best.label.lower() in detected_labels
        if confirmed_by_yolo:
            st.toast(f"Confirmed Match: {best.label} ({best.probability:.1%})", icon="🎯")
            badge_text = "✅ Confirmed by YOLOv8n + MobileNetV2"
            border_color = "#10B981"
            bg_grad = "linear-gradient(135deg, #ECFDF5, #FFFFFF)"
            title_color = "#047857"
        else:
            badge_text = "⚠️ Classifier-Only Match (Not localized by YOLOv8n — may be outside the 20 VOC classes)"
            border_color = "#F59E0B"
            bg_grad = "linear-gradient(135deg, #FFFBEB, #FFFFFF)"
            title_color = "#B45309"

        st.markdown(
            f"""
            <div style="padding:14px 18px;border-radius:14px;margin:10px 0 14px 0;
                        background:{bg_grad};border:1.5px solid {border_color};
                        box-shadow:0 6px 18px rgba(30,27,30,0.06);">
                <div style="font-size:11px;font-weight:800;letter-spacing:0.07em;text-transform:uppercase;color:{title_color};">
                    ✦ Applicable Classification Spotlight (Top Match)
                </div>
                <div style="display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:12px;margin-top:6px;">
                    <div style="font-size:1.35rem;font-weight:800;color:#1E1B1E;">
                        {best.label.upper()}
                    </div>
                    <div style="display:flex;gap:18px;font-size:0.9rem;color:#3D3335;">
                        <span>Probability: <strong style="color:{title_color};">{best.probability:.2%}</strong></span>
                        <span>Threshold: <strong>{best.threshold:.2f}</strong></span>
                        <span><strong>{badge_text}</strong></span>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    if not result.detections and matched_cls:
        st.warning(
            "**Out-of-Domain Notice:** YOLOv8n detected **0 objects** from the 20 supported PASCAL VOC 2007 "
            "categories listed in the sidebar. If you uploaded an object outside those 20 classes (such as a "
            "**tomato**, food, or unsupported item), MobileNetV2 may assign the closest visual VOC label."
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


def render_qa_page() -> None:
    """Interactive Q&A assistant answering any question about AuraLens, models, and metrics."""
    st.markdown("### 💬 Ask AuraLens — Project & Model Q&A")
    st.caption(
        "Ask any question about YOLOv8n, MobileNetV2, PASCAL VOC 2007, evaluation metrics, or the tech stack."
    )

    if "qa_history" not in st.session_state:
        st.session_state["qa_history"] = []

    st.markdown("**Quick Questions:**")
    q_cols = st.columns(3)
    for idx, q_text in enumerate(QUICK_QUESTIONS):
        if q_cols[idx % 3].button(q_text, key=f"quick_q_{idx}", use_container_width=True):
            st.session_state["qa_history"].append(("user", q_text))
            st.session_state["qa_history"].append(("assistant", answer_project_question(q_text)))

    with st.form("qa_form", clear_on_submit=True):
        user_q = st.text_input(
            "Ask a question",
            placeholder="e.g., What is YOLOv8n? How accurate is MobileNetV2? Why did tomato fail?",
        )
        ask_clicked = st.form_submit_button("Ask", type="primary")
        if ask_clicked and user_q.strip():
            st.session_state["qa_history"].append(("user", user_q.strip()))
            st.session_state["qa_history"].append(("assistant", answer_project_question(user_q)))

    for role, msg in reversed(st.session_state["qa_history"][-8:]):
        if role == "user":
            st.markdown(f"**You:** {msg}")
        else:
            st.info(msg)


def main() -> None:
    user_name, user_email = handle_account_and_celebration()
    if not user_name:
        render_login_page()
        return

    status = check_artifacts_status()
    render_categories_sidebar(user_name, user_email)
    render_editorial_hero()
    render_missing_artifacts_notice(status)

    nav_col, conf_col = st.columns([2.5, 1.2])
    with nav_col:
        section = st.radio(
            "Workspace Mode",
            options=["Image Analysis", "Live Camera", "Video Processing", "Ask AuraLens 💬"],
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
        render_image_detection_page(conf_threshold, 0.35)
    elif section == "Live Camera":
        render_webcam_page(conf_threshold, 0.35, 0)
    elif section == "Video Processing":
        render_video_detection_page(conf_threshold, 0.35)
    elif section == "Ask AuraLens 💬":
        render_qa_page()

    render_roaming_character(user_name=user_name, user_email=user_email)

    st.markdown(
        """
        <div class="web-footer">
            <span>( AuraLens ✳ Soft Studio ) — Real-Time Object Detection &amp; Classification</span>
            <span>YOLOv8n + MobileNetV2 • PASCAL VOC 2007</span>
        </div>
        """,
        unsafe_allow_html=True,
    )


if __name__ == "__main__":
    main()
