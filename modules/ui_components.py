"""Animated SVG characters, snow particles, and presentation UI components."""

from __future__ import annotations

import streamlit as st
import streamlit.components.v1 as components


def render_snowfall_overlay(enabled: bool = True) -> None:
    """Render a smooth, non-blocking falling snow/particle backdrop using pure CSS."""
    if not enabled:
        return

    flakes = []
    positions = [4, 9, 15, 21, 27, 33, 39, 46, 52, 58, 64, 70, 76, 82, 88, 94]
    durations = [7, 10, 8, 12, 9, 11, 7.5, 13, 8.5, 10.5, 9.5, 12.5, 8, 11.5, 9, 10]
    delays = [0, 1.5, 3, 0.7, 2.2, 4.1, 1.1, 2.8, 0.4, 3.6, 1.9, 4.5, 0.9, 2.5, 3.3, 1.4]
    sizes = [5, 7, 4, 8, 6, 5, 7, 4, 6, 8, 5, 7, 4, 6, 8, 5]

    for left, dur, delay, size in zip(positions, durations, delays, sizes):
        flakes.append(
            f'<div class="snow-particle" style="left:{left}%;width:{size}px;height:{size}px;'
            f'animation-duration:{dur}s;animation-delay:{delay}s;"></div>'
        )

    st.markdown(
        f"""
        <style>
        .snow-container {{
            position: fixed;
            top: 0;
            left: 0;
            width: 100vw;
            height: 100vh;
            pointer-events: none;
            z-index: 999;
            overflow: hidden;
        }}
        .snow-particle {{
            position: absolute;
            top: -16px;
            border-radius: 50%;
            background: radial-gradient(circle, rgba(255,255,255,0.95) 0%, rgba(125,211,252,0.55) 70%, transparent 100%);
            box-shadow: 0 0 8px rgba(125, 211, 252, 0.65);
            animation-name: snowfallDrop;
            animation-timing-function: linear;
            animation-iteration-count: infinite;
        }}
        @keyframes snowfallDrop {{
            0% {{
                transform: translateY(-20px) translateX(0px) rotate(0deg);
                opacity: 0;
            }}
            10% {{
                opacity: 0.85;
            }}
            50% {{
                transform: translateY(50vh) translateX(18px) rotate(180deg);
                opacity: 0.7;
            }}
            90% {{
                opacity: 0.8;
            }}
            100% {{
                transform: translateY(105vh) translateX(-14px) rotate(360deg);
                opacity: 0;
            }}
        }}
        </style>
        <div class="snow-container">
            {''.join(flakes)}
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_animated_hero_banner() -> None:
    """Render an interactive, animated hero banner with an AI Vision Robot character."""
    components.html(
        """
        <!DOCTYPE html>
        <html>
        <head>
        <style>
            * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Segoe UI', system-ui, sans-serif; }
            body { background: transparent; overflow: hidden; }
            .hero {
                position: relative;
                display: flex;
                align-items: center;
                justify-content: space-between;
                gap: 20px;
                padding: 22px 28px;
                border-radius: 18px;
                background: linear-gradient(135deg, #0f172a 0%, #1e1b4b 50%, #0f172a 100%);
                border: 1px solid rgba(56, 189, 248, 0.38);
                box-shadow: 0 14px 36px rgba(2, 6, 23, 0.65), inset 0 1px 0 rgba(255,255,255,0.08);
                color: #f8fafc;
                overflow: hidden;
            }
            .grid-bg {
                position: absolute;
                inset: 0;
                background-image:
                    linear-gradient(rgba(56, 189, 248, 0.06) 1px, transparent 1px),
                    linear-gradient(90deg, rgba(56, 189, 248, 0.06) 1px, transparent 1px);
                background-size: 28px 28px;
                pointer-events: none;
            }
            .text-col { position: relative; z-index: 2; max-width: 72%; }
            .badge {
                display: inline-flex;
                align-items: center;
                gap: 8px;
                padding: 5px 12px;
                border-radius: 999px;
                font-size: 11px;
                font-weight: 700;
                letter-spacing: 0.08em;
                text-transform: uppercase;
                color: #38bdf8;
                background: rgba(56, 189, 248, 0.14);
                border: 1px solid rgba(56, 189, 248, 0.38);
                margin-bottom: 10px;
            }
            .dot {
                width: 8px;
                height: 8px;
                border-radius: 50%;
                background: #34d399;
                box-shadow: 0 0 10px #34d399;
                animation: pulseDot 1.6s ease-in-out infinite;
            }
            @keyframes pulseDot {
                0%, 100% { transform: scale(1); opacity: 1; }
                50% { transform: scale(1.45); opacity: 0.55; }
            }
            h1 {
                font-size: 28px;
                font-weight: 800;
                line-height: 1.18;
                background: linear-gradient(90deg, #ffffff 0%, #7dd3fc 52%, #c4b5fd 100%);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                margin-bottom: 8px;
            }
            p {
                font-size: 14px;
                color: #cbd5e1;
                line-height: 1.45;
            }
            .mascot-col {
                position: relative;
                z-index: 2;
                width: 155px;
                height: 135px;
                display: flex;
                align-items: center;
                justify-content: center;
                flex-shrink: 0;
            }
            .bot-float {
                animation: botFloat 3.4s ease-in-out infinite;
            }
            @keyframes botFloat {
                0%, 100% { transform: translateY(0px); }
                50% { transform: translateY(-9px); }
            }
            .eye-blink {
                transform-origin: center;
                animation: blink 4s infinite;
            }
            @keyframes blink {
                0%, 92%, 100% { transform: scaleY(1); }
                96% { transform: scaleY(0.1); }
            }
            .scan-beam {
                animation: scanMove 2.6s ease-in-out infinite;
            }
            @keyframes scanMove {
                0%, 100% { transform: translateY(-10px); opacity: 0.35; }
                50% { transform: translateY(14px); opacity: 0.95; }
            }
            .orbit-ring {
                transform-origin: 78px 68px;
                animation: spinSlow 9s linear infinite;
            }
            @keyframes spinSlow {
                from { transform: rotate(0deg); }
                to { transform: rotate(360deg); }
            }
        </style>
        </head>
        <body>
            <div class="hero">
                <div class="grid-bg"></div>
                <div class="text-col">
                    <div class="badge"><span class="dot"></span> PASCAL VOC 2007 • 20 CLASSES • LIVE AI VISION</div>
                    <h1>Real-Time Object Detection &amp; Classification</h1>
                    <p>Dual-model computer vision pipeline combining <strong>YOLOv8n</strong> bounding-box localization with <strong>MobileNetV2</strong> threshold-optimized classification.</p>
                </div>
                <div class="mascot-col">
                    <svg width="155" height="135" viewBox="0 0 155 135" fill="none" xmlns="http://www.w3.org/2000/svg">
                        <!-- Orbiting detection ring -->
                        <g class="orbit-ring">
                            <circle cx="78" cy="68" r="56" stroke="rgba(56,189,248,0.28)" stroke-width="1.5" stroke-dasharray="6 6"/>
                            <circle cx="78" cy="12" r="4" fill="#38bdf8"/>
                            <circle cx="134" cy="68" r="3.5" fill="#a78bfa"/>
                            <circle cx="78" cy="124" r="3.5" fill="#34d399"/>
                        </g>
                        <!-- Floating AI Vision Bot -->
                        <g class="bot-float">
                            <!-- Antenna -->
                            <line x1="78" y1="22" x2="78" y2="33" stroke="#7dd3fc" stroke-width="3" stroke-linecap="round"/>
                            <circle cx="78" cy="19" r="5" fill="#34d399"/>
                            <!-- Head / Visor -->
                            <rect x="42" y="33" width="72" height="52" rx="16" fill="#1e293b" stroke="#38bdf8" stroke-width="2.5"/>
                            <rect x="50" y="42" width="56" height="32" rx="10" fill="#0f172a"/>
                            <!-- Blinking eyes -->
                            <g class="eye-blink">
                                <circle cx="66" cy="58" r="6" fill="#38bdf8"/>
                                <circle cx="90" cy="58" r="6" fill="#38bdf8"/>
                                <circle cx="68" cy="56" r="2" fill="#ffffff"/>
                                <circle cx="92" cy="56" r="2" fill="#ffffff"/>
                            </g>
                            <!-- Animated scanner beam -->
                            <line class="scan-beam" x1="52" y1="58" x2="104" y2="58" stroke="#34d399" stroke-width="2" stroke-linecap="round"/>
                            <!-- Body -->
                            <rect x="52" y="88" width="52" height="24" rx="10" fill="#1e293b" stroke="#818cf8" stroke-width="2"/>
                            <rect x="65" y="95" width="26" height="8" rx="4" fill="#38bdf8" opacity="0.8"/>
                            <!-- Side ears / sensors -->
                            <rect x="35" y="50" width="7" height="18" rx="3.5" fill="#6366f1"/>
                            <rect x="114" y="50" width="7" height="18" rx="3.5" fill="#6366f1"/>
                        </g>
                    </svg>
                </div>
            </div>
        </body>
        </html>
        """,
        height=162,
    )


def render_animated_mode_illustration(mode: str) -> None:
    """Render a compact animated SVG character/illustration for empty states."""
    if mode == "image":
        title = "Drop an Image to Scan"
        subtitle = "YOLOv8n detects objects • MobileNetV2 classifies 20 VOC categories"
        svg = """
        <svg width="86" height="86" viewBox="0 0 90 90" fill="none" xmlns="http://www.w3.org/2000/svg">
            <rect x="12" y="16" width="66" height="58" rx="12" fill="#0f172a" stroke="#38bdf8" stroke-width="2.2"/>
            <circle cx="34" cy="36" r="7" fill="#fbbf24"/>
            <path d="M20 62 L38 44 L50 56 L60 46 L72 62 Z" fill="#34d399" opacity="0.85"/>
            <rect x="18" y="24" width="54" height="3" rx="1.5" fill="#38bdf8">
                <animate attributeName="y" values="24;62;24" dur="2.5s" repeatCount="indefinite"/>
            </rect>
        </svg>
        """
    elif mode == "webcam":
        title = "Camera Vision Ready"
        subtitle = "Click Start Webcam above to launch real-time bounding-box tracking"
        svg = """
        <svg width="86" height="86" viewBox="0 0 90 90" fill="none" xmlns="http://www.w3.org/2000/svg">
            <rect x="14" y="24" width="48" height="40" rx="10" fill="#0f172a" stroke="#818cf8" stroke-width="2.2"/>
            <path d="M62 36 L78 26 V62 L62 52 Z" fill="#1e293b" stroke="#38bdf8" stroke-width="2"/>
            <circle cx="38" cy="44" r="11" fill="#1e293b" stroke="#38bdf8" stroke-width="2"/>
            <circle cx="38" cy="44" r="5" fill="#34d399">
                <animate attributeName="r" values="4;6.5;4" dur="1.6s" repeatCount="indefinite"/>
            </circle>
        </svg>
        """
    else:
        title = "Video Frame Analyzer"
        subtitle = "Upload MP4, AVI, or MOV to process frame-by-frame and export annotated MP4"
        svg = """
        <svg width="86" height="86" viewBox="0 0 90 90" fill="none" xmlns="http://www.w3.org/2000/svg">
            <rect x="12" y="18" width="66" height="54" rx="10" fill="#0f172a" stroke="#34d399" stroke-width="2.2"/>
            <polygon points="38,33 38,57 58,45" fill="#38bdf8">
                <animate attributeName="opacity" values="0.65;1;0.65" dur="1.8s" repeatCount="indefinite"/>
            </polygon>
        </svg>
        """

    st.markdown(
        f"""
        <div style="display:flex;align-items:center;gap:18px;padding:16px 20px;border-radius:14px;
                    background:rgba(15,23,42,0.72);border:1px dashed rgba(56,189,248,0.42);margin-top:8px;">
            <div style="flex-shrink:0;">{svg}</div>
            <div>
                <div style="font-size:1.05rem;font-weight:700;color:#f8fafc;">{title}</div>
                <div style="font-size:0.88rem;color:#94a3b8;margin-top:3px;">{subtitle}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
