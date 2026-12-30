"""Interactive SVG viewfinder and editorial UI components for VisionDetect."""

from __future__ import annotations

import streamlit as st
import streamlit.components.v1 as components


def render_studio_hero_banner() -> None:
    """Render a vibrant split hero banner with an interactive clickable detection viewfinder."""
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
                padding: 26px 30px;
                border-radius: 20px;
                background: linear-gradient(135deg, #ffffff 0%, #ecfeff 45%, #eef2ff 100%);
                border: 1px solid #cbd5e1;
                box-shadow: 0 14px 36px rgba(15, 23, 42, 0.08);
            }
            .left { max-width: 58%; }
            .eyebrow {
                display: inline-flex;
                align-items: center;
                gap: 7px;
                padding: 5px 12px;
                border-radius: 999px;
                font-size: 11px;
                font-weight: 700;
                letter-spacing: 0.07em;
                text-transform: uppercase;
                color: #0f766e;
                background: linear-gradient(135deg, #ccfbf1, #e0e7ff);
                border: 1px solid #99f6e4;
                margin-bottom: 12px;
            }
            .dot {
                width: 7px;
                height: 7px;
                border-radius: 50%;
                background: #0d9488;
                animation: pulse 1.6s ease-in-out infinite;
            }
            @keyframes pulse {
                0%, 100% { transform: scale(1); opacity: 1; }
                50% { transform: scale(1.45); opacity: 0.45; }
            }
            h1 {
                font-size: 30px;
                font-weight: 800;
                line-height: 1.15;
                color: #0f172a;
                letter-spacing: -0.025em;
                margin-bottom: 10px;
            }
            .accent {
                background: linear-gradient(90deg, #0d9488, #4f46e5);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
            }
            p {
                font-size: 14px;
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
                padding: 6px 12px;
                border-radius: 10px;
                font-size: 12px;
                font-weight: 700;
                color: #1e293b;
                background: #ffffff;
                border: 1px solid #cbd5e1;
                box-shadow: 0 2px 6px rgba(15, 23, 42, 0.04);
            }
            .right-wrap {
                flex-shrink: 0;
                width: 310px;
                background: #0f172a;
                border-radius: 16px;
                padding: 10px;
                border: 1px solid #334155;
                box-shadow: 0 16px 32px rgba(15, 23, 42, 0.22);
            }
            .vf-bar {
                display: flex;
                align-items: center;
                justify-content: space-between;
                margin-bottom: 8px;
                padding: 0 4px;
            }
            .vf-title {
                color: #94a3b8;
                font-size: 11px;
                font-weight: 700;
                letter-spacing: 0.05em;
                text-transform: uppercase;
            }
            .vf-btns {
                display: flex;
                gap: 6px;
            }
            .vf-btn {
                border: 1px solid #334155;
                background: #1e293b;
                color: #e2e8f0;
                font-size: 10.5px;
                font-weight: 600;
                padding: 3px 8px;
                border-radius: 6px;
                cursor: pointer;
                transition: all 0.15s ease;
            }
            .vf-btn:hover, .vf-btn.active {
                background: #0d9488;
                border-color: #14b8a6;
                color: #ffffff;
            }
            .scan-line {
                animation: scanY 2.8s ease-in-out infinite;
            }
            @keyframes scanY {
                0%, 100% { transform: translateY(-42px); opacity: 0.35; }
                50% { transform: translateY(42px); opacity: 0.95; }
            }
        </style>
        </head>
        <body>
            <div class="hero">
                <div class="left">
                    <div class="eyebrow"><span class="dot"></span> PASCAL VOC 2007 • DUAL-MODEL VISION SUITE</div>
                    <h1>Real-Time <span class="accent">Object Detection</span> &amp; Classification</h1>
                    <p>Analyze images, stream live camera frames, or process videos with <strong>YOLOv8n</strong> bounding-box localization and <strong>MobileNetV2</strong> threshold-optimized classification.</p>
                    <div class="specs">
                        <span class="spec-pill">⚡ YOLOv8n • 70.5% mAP@50</span>
                        <span class="spec-pill">🧠 MobileNetV2 • 62.3% F1</span>
                        <span class="spec-pill">🏷️ 20 VOC Classes</span>
                    </div>
                </div>
                <div class="right-wrap">
                    <div class="vf-bar">
                        <span class="vf-title">Interactive Preview</span>
                        <div class="vf-btns">
                            <button class="vf-btn active" id="btn-street" onclick="setScene('street')">Street</button>
                            <button class="vf-btn" id="btn-room" onclick="setScene('room')">Indoor</button>
                            <button class="vf-btn active" id="btn-boxes" onclick="toggleBoxes()">Boxes: ON</button>
                        </div>
                    </div>
                    <svg id="vf-svg" width="290" height="134" viewBox="0 0 290 134" fill="none" xmlns="http://www.w3.org/2000/svg">
                        <rect width="290" height="134" rx="10" fill="#111827"/>
                        <!-- Scene 1: Street -->
                        <g id="scene-street">
                            <line x1="12" y1="108" x2="278" y2="108" stroke="#334155" stroke-width="1.5"/>
                            <rect x="34" y="72" width="84" height="30" rx="7" fill="#334155"/>
                            <rect x="50" y="58" width="48" height="18" rx="5" fill="#475569"/>
                            <circle cx="54" cy="104" r="7" fill="#1e293b" stroke="#64748b" stroke-width="2"/>
                            <circle cx="98" cy="104" r="7" fill="#1e293b" stroke="#64748b" stroke-width="2"/>
                            <circle cx="212" cy="48" r="10" fill="#475569"/>
                            <rect x="200" y="60" width="24" height="44" rx="6" fill="#334155"/>
                            <g class="det-box">
                                <rect x="28" y="52" width="96" height="60" rx="4" stroke="#14b8a6" stroke-width="2" stroke-dasharray="5 3"/>
                                <rect x="28" y="36" width="60" height="16" rx="3" fill="#14b8a6"/>
                                <text x="33" y="47" fill="#0f172a" font-size="9.5" font-weight="700">car 0.94</text>
                            </g>
                            <g class="det-box">
                                <rect x="192" y="34" width="40" height="74" rx="4" stroke="#818cf8" stroke-width="2"/>
                                <rect x="192" y="18" width="70" height="16" rx="3" fill="#818cf8"/>
                                <text x="197" y="29" fill="#ffffff" font-size="9.5" font-weight="700">person 0.91</text>
                            </g>
                        </g>
                        <!-- Scene 2: Indoor -->
                        <g id="scene-room" style="display:none;">
                            <line x1="12" y1="108" x2="278" y2="108" stroke="#334155" stroke-width="1.5"/>
                            <rect x="32" y="66" width="92" height="38" rx="6" fill="#334155"/>
                            <rect x="38" y="54" width="80" height="16" rx="4" fill="#475569"/>
                            <rect x="172" y="42" width="74" height="46" rx="4" fill="#1e293b" stroke="#475569" stroke-width="2"/>
                            <rect x="202" y="88" width="14" height="16" fill="#475569"/>
                            <g class="det-box">
                                <rect x="26" y="48" width="104" height="60" rx="4" stroke="#f59e0b" stroke-width="2"/>
                                <rect x="26" y="32" width="64" height="16" rx="3" fill="#f59e0b"/>
                                <text x="31" y="43" fill="#0f172a" font-size="9.5" font-weight="700">sofa 0.89</text>
                            </g>
                            <g class="det-box">
                                <rect x="166" y="36" width="86" height="72" rx="4" stroke="#38bdf8" stroke-width="2" stroke-dasharray="5 3"/>
                                <rect x="166" y="20" width="82" height="16" rx="3" fill="#38bdf8"/>
                                <text x="171" y="31" fill="#0f172a" font-size="9.5" font-weight="700">tvmonitor 0.92</text>
                            </g>
                        </g>
                        <line class="scan-line" x1="12" y1="67" x2="278" y2="67" stroke="#2dd4bf" stroke-width="1.5" opacity="0.75"/>
                    </svg>
                </div>
            </div>
            <script>
                let boxesOn = true;
                function setScene(name) {
                    document.getElementById('scene-street').style.display = name === 'street' ? 'inline' : 'none';
                    document.getElementById('scene-room').style.display = name === 'room' ? 'inline' : 'none';
                    document.getElementById('btn-street').classList.toggle('active', name === 'street');
                    document.getElementById('btn-room').classList.toggle('active', name === 'room');
                }
                function toggleBoxes() {
                    boxesOn = !boxesOn;
                    document.querySelectorAll('.det-box').forEach(el => {
                        el.style.display = boxesOn ? 'inline' : 'none';
                    });
                    const btn = document.getElementById('btn-boxes');
                    btn.textContent = boxesOn ? 'Boxes: ON' : 'Boxes: OFF';
                    btn.classList.toggle('active', boxesOn);
                }
            </script>
        </body>
        </html>
        """,
        height=268,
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
                    background:#ffffff;border:1px dashed #cbd5e1;margin-top:8px;
                    box-shadow:0 4px 14px rgba(15,23,42,0.04);">
            <div style="flex-shrink:0;">{svg}</div>
            <div>
                <div style="font-size:1rem;font-weight:700;color:#0f172a;">{title}</div>
                <div style="font-size:0.86rem;color:#64748b;margin-top:2px;">{subtitle}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
