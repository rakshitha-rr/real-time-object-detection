"""Editorial SVG illustrations and live-viewfinder components for Vision Studio UI."""

from __future__ import annotations

import streamlit as st
import streamlit.components.v1 as components


def render_studio_hero_banner() -> None:
    """Render an editorial split hero banner with an animated detection viewfinder."""
    components.html(
        """
        <!DOCTYPE html>
        <html>
        <head>
        <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;600;700;800&display=swap" rel="stylesheet">
        <style>
            * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Plus Jakarta Sans', 'Segoe UI', system-ui, sans-serif; }
            body { background: transparent; overflow: hidden; }
            .hero {
                display: flex;
                align-items: center;
                justify-content: space-between;
                gap: 28px;
                padding: 28px 32px;
                border-radius: 18px;
                background: linear-gradient(135deg, #ffffff 0%, #f0fdfa 55%, #eef2ff 100%);
                border: 1px solid #e2e8f0;
                box-shadow: 0 10px 30px rgba(15, 23, 42, 0.06);
            }
            .left { max-width: 62%; }
            .eyebrow {
                display: inline-flex;
                align-items: center;
                gap: 7px;
                padding: 4px 11px;
                border-radius: 999px;
                font-size: 11px;
                font-weight: 700;
                letter-spacing: 0.07em;
                text-transform: uppercase;
                color: #0f766e;
                background: #ccfbf1;
                margin-bottom: 12px;
            }
            .dot {
                width: 7px;
                height: 7px;
                border-radius: 50%;
                background: #0d9488;
                animation: pulse 1.8s ease-in-out infinite;
            }
            @keyframes pulse {
                0%, 100% { transform: scale(1); opacity: 1; }
                50% { transform: scale(1.4); opacity: 0.45; }
            }
            h1 {
                font-size: 30px;
                font-weight: 800;
                line-height: 1.15;
                color: #0f172a;
                letter-spacing: -0.025em;
                margin-bottom: 10px;
            }
            .accent { color: #0d9488; }
            p {
                font-size: 14.5px;
                color: #475569;
                line-height: 1.55;
                margin-bottom: 16px;
            }
            .specs {
                display: flex;
                flex-wrap: wrap;
                gap: 8px;
            }
            .spec-pill {
                padding: 5px 12px;
                border-radius: 8px;
                font-size: 12px;
                font-weight: 600;
                color: #1e293b;
                background: #ffffff;
                border: 1px solid #cbd5e1;
            }
            .right {
                flex-shrink: 0;
                width: 260px;
                height: 155px;
                border-radius: 14px;
                background: #0f172a;
                border: 1px solid #1e293b;
                box-shadow: 0 12px 24px rgba(15, 23, 42, 0.16);
                display: flex;
                align-items: center;
                justify-content: center;
                overflow: hidden;
                cursor: pointer;
                transition: transform 0.25s ease, box-shadow 0.25s ease;
            }
            .right:hover {
                transform: translateY(-3px) scale(1.02);
                box-shadow: 0 16px 32px rgba(13, 148, 136, 0.22);
                border-color: #14b8a6;
            }
            .box-interactive {
                transition: opacity 0.25s ease, transform 0.25s ease;
                cursor: pointer;
            }
            .box-interactive:hover {
                filter: drop-shadow(0 0 6px #2dd4bf);
            }
            .scan-line {
                animation: scanY 3s ease-in-out infinite;
            }
            @keyframes scanY {
                0%, 100% { transform: translateY(-48px); opacity: 0.35; }
                50% { transform: translateY(48px); opacity: 0.9; }
            }
            .box-pulse {
                animation: boxGlow 2.4s ease-in-out infinite;
            }
            @keyframes boxGlow {
                0%, 100% { opacity: 0.85; }
                50% { opacity: 1; }
            }
        </style>
        </head>
        <body>
            <div class="hero">
                <div class="left">
                    <div class="eyebrow"><span class="dot"></span> PASCAL VOC 2007 • DUAL-MODEL VISION SUITE</div>
                    <h1>Real-Time <span class="accent">Object Detection</span> &amp; Classification</h1>
                    <p>Upload images, stream your webcam, or analyze video frame-by-frame with <strong>YOLOv8n</strong> localization and <strong>MobileNetV2</strong> class-optimized scoring.</p>
                    <div class="specs">
                        <span class="spec-pill">YOLOv8n • 70.5% mAP@50</span>
                        <span class="spec-pill">MobileNetV2 • 62.3% F1</span>
                        <span class="spec-pill">20 VOC Categories</span>
                    </div>
                </div>
                <div class="right">
                    <svg width="248" height="145" viewBox="0 0 248 145" fill="none" xmlns="http://www.w3.org/2000/svg">
                        <!-- Subtle street/scene silhouette -->
                        <rect x="8" y="10" width="232" height="125" rx="8" fill="#111827"/>
                        <line x1="12" y1="112" x2="236" y2="112" stroke="#334155" stroke-width="1.5"/>
                        <!-- Car silhouette -->
                        <rect x="30" y="76" width="76" height="28" rx="6" fill="#334155"/>
                        <rect x="44" y="64" width="44" height="16" rx="4" fill="#475569"/>
                        <circle cx="48" cy="106" r="7" fill="#1e293b" stroke="#64748b" stroke-width="2"/>
                        <circle cx="88" cy="106" r="7" fill="#1e293b" stroke="#64748b" stroke-width="2"/>
                        <!-- Person silhouette -->
                        <circle cx="176" cy="54" r="9" fill="#475569"/>
                        <rect x="165" y="65" width="22" height="42" rx="6" fill="#334155"/>
                        <!-- Animated Detection Box 1: car -->
                        <g class="box-pulse">
                            <rect x="24" y="58" width="88" height="56" rx="4" stroke="#14b8a6" stroke-width="2" stroke-dasharray="5 3"/>
                            <rect x="24" y="42" width="58" height="16" rx="3" fill="#14b8a6"/>
                            <text x="29" y="53" fill="#0f172a" font-size="9.5" font-weight="700" font-family="sans-serif">car 0.94</text>
                        </g>
                        <!-- Animated Detection Box 2: person -->
                        <g class="box-pulse">
                            <rect x="157" y="40" width="38" height="72" rx="4" stroke="#818cf8" stroke-width="2"/>
                            <rect x="157" y="24" width="68" height="16" rx="3" fill="#818cf8"/>
                            <text x="162" y="35" fill="#ffffff" font-size="9.5" font-weight="700" font-family="sans-serif">person 0.91</text>
                        </g>
                        <!-- Animated Scanner Line -->
                        <line class="scan-line" x1="12" y1="72" x2="236" y2="72" stroke="#2dd4bf" stroke-width="1.5" opacity="0.7"/>
                    </svg>
                </div>
            </div>
        </body>
        </html>
        """,
        height=218,
    )


def render_animated_mode_illustration(mode: str) -> None:
    """Render a clean, light-mode animated SVG empty-state card."""
    if mode == "image":
        title = "Upload an image to analyze"
        subtitle = "Supports JPG, JPEG, and PNG • Runs YOLOv8n + MobileNetV2 simultaneously"
        svg = """
        <svg width="64" height="64" viewBox="0 0 64 64" fill="none" xmlns="http://www.w3.org/2000/svg">
            <rect x="8" y="10" width="48" height="44" rx="10" fill="#f0fdfa" stroke="#0d9488" stroke-width="2"/>
            <circle cx="24" cy="25" r="5" fill="#f59e0b"/>
            <path d="M14 45 L27 32 L36 41 L43 34 L50 45 Z" fill="#14b8a6" opacity="0.75"/>
            <rect x="12" y="16" width="40" height="2.5" rx="1.25" fill="#0d9488">
                <animate attributeName="y" values="16;46;16" dur="2.6s" repeatCount="indefinite"/>
            </rect>
        </svg>
        """
    elif mode == "webcam":
        title = "Camera feed is ready"
        subtitle = "Use Browser Camera for deployed web access, or Local OpenCV Stream on localhost"
        svg = """
        <svg width="64" height="64" viewBox="0 0 64 64" fill="none" xmlns="http://www.w3.org/2000/svg">
            <rect x="10" y="18" width="34" height="28" rx="7" fill="#eef2ff" stroke="#4f46e5" stroke-width="2"/>
            <path d="M44 26 L55 19 V45 L44 38 Z" fill="#e0e7ff" stroke="#4f46e5" stroke-width="2"/>
            <circle cx="27" cy="32" r="7" fill="#ffffff" stroke="#0d9488" stroke-width="2"/>
            <circle cx="27" cy="32" r="3.5" fill="#0d9488">
                <animate attributeName="r" values="2.5;4.5;2.5" dur="1.7s" repeatCount="indefinite"/>
            </circle>
        </svg>
        """
    else:
        title = "Upload a video for frame-by-frame detection"
        subtitle = "Supports MP4, AVI, and MOV • Preserves resolution & exports annotated MP4"
        svg = """
        <svg width="64" height="64" viewBox="0 0 64 64" fill="none" xmlns="http://www.w3.org/2000/svg">
            <rect x="8" y="12" width="48" height="40" rx="9" fill="#f0fdfa" stroke="#0d9488" stroke-width="2"/>
            <polygon points="27,23 27,41 42,32" fill="#0d9488">
                <animate attributeName="opacity" values="0.6;1;0.6" dur="1.8s" repeatCount="indefinite"/>
            </polygon>
        </svg>
        """

    st.markdown(
        f"""
        <div style="display:flex;align-items:center;gap:16px;padding:18px 20px;border-radius:14px;
                    background:#ffffff;border:1px dashed #cbd5e1;margin-top:8px;">
            <div style="flex-shrink:0;">{svg}</div>
            <div>
                <div style="font-size:1rem;font-weight:700;color:#0f172a;">{title}</div>
                <div style="font-size:0.86rem;color:#64748b;margin-top:2px;">{subtitle}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
