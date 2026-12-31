"""Soft editorial hero, roaming character, and UI illustrations for VisionDetect."""

from __future__ import annotations

import streamlit as st
import streamlit.components.v1 as components


def render_editorial_hero() -> None:
    """Render a soft blush-cream editorial hero with arched tilted cards."""
    components.html(
        """
        <!DOCTYPE html>
        <html>
        <head>
        <link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
        <style>
            * { box-sizing: border-box; margin: 0; padding: 0; }
            body {
                background: transparent;
                font-family: 'Plus Jakarta Sans', system-ui, sans-serif;
                overflow: hidden;
            }
            .stage {
                position: relative;
                border-radius: 24px;
                background:
                    radial-gradient(ellipse 65% 55% at 50% 35%, rgba(232, 93, 74, 0.14), transparent 72%),
                    linear-gradient(180deg, #FFFFFF 0%, #FFF1EE 68%, #FDE4E0 100%);
                border: 1px solid #F5CFC9;
                padding: 22px 26px 24px 26px;
                color: #1E1B1E;
                overflow: hidden;
                box-shadow: 0 14px 36px rgba(232, 93, 74, 0.10);
            }
            .star {
                position: absolute;
                color: #E85D4A;
                font-size: 13px;
                opacity: 0.55;
                animation: twinkle 3.2s ease-in-out infinite;
                pointer-events: none;
            }
            @keyframes twinkle {
                0%, 100% { transform: scale(0.85) rotate(0deg); opacity: 0.3; }
                50% { transform: scale(1.25) rotate(18deg); opacity: 0.85; }
            }

            .top-meta {
                display: flex;
                justify-content: space-between;
                align-items: center;
                font-size: 11px;
                color: #6B5B5E;
                letter-spacing: 0.04em;
                margin-bottom: 10px;
            }
            .pill-tag {
                padding: 4px 12px;
                border-radius: 999px;
                background: rgba(255, 255, 255, 0.85);
                border: 1px solid #F2C6BF;
                font-weight: 600;
            }
            .pill-tag b { color: #D9483B; }

            .headline-zone {
                text-align: center;
                padding: 4px 0 6px 0;
            }
            .hero-title {
                font-family: 'Instrument Serif', Georgia, serif;
                font-style: italic;
                font-size: 50px;
                line-height: 0.98;
                font-weight: 400;
                letter-spacing: -0.02em;
                color: #1E1B1E;
            }
            .hero-title .starburst {
                display: inline-block;
                color: #E85D4A;
                font-style: normal;
                margin: 0 6px;
                animation: spinStar 14s linear infinite;
            }
            @keyframes spinStar {
                from { transform: rotate(0deg); }
                to { transform: rotate(360deg); }
            }
            .hero-sub {
                margin-top: 8px;
                font-size: 13.5px;
                color: #5C4E51;
                font-weight: 500;
            }
            .hero-sub em {
                font-family: 'Instrument Serif', Georgia, serif;
                font-style: italic;
                font-size: 17px;
                color: #D9483B;
            }

            .crosshair-line {
                display: flex;
                align-items: center;
                gap: 10px;
                margin: 14px 0 14px 0;
                color: #9A8488;
                font-size: 12px;
                font-family: monospace;
            }
            .crosshair-line .line {
                flex: 1;
                height: 1px;
                background: linear-gradient(90deg, transparent, #E8C5BF, transparent);
            }

            .fan-row {
                display: flex;
                justify-content: center;
                align-items: flex-end;
                gap: 12px;
                padding-top: 4px;
            }
            .fan-card {
                width: 165px;
                padding: 12px 12px;
                border-radius: 16px;
                background: rgba(255, 255, 255, 0.88);
                border: 1px solid #F2CFC9;
                box-shadow: 0 6px 16px rgba(30, 27, 30, 0.05);
                text-align: center;
                transition: transform 0.25s ease, border-color 0.25s ease, box-shadow 0.25s ease;
            }
            .fan-card:hover {
                transform: translateY(-7px) scale(1.04) !important;
                border-color: #E85D4A;
                box-shadow: 0 12px 24px rgba(232, 93, 74, 0.16);
            }
            .fan-card.c0 { transform: rotate(-6deg) translateY(10px); }
            .fan-card.c1 { transform: rotate(-3deg) translateY(4px); }
            .fan-card.c2 {
                transform: translateY(-4px);
                background: linear-gradient(160deg, #FFF7F5, #FFE4DF);
                border-color: #E85D4A;
            }
            .fan-card.c3 { transform: rotate(3deg) translateY(4px); }
            .fan-card.c4 { transform: rotate(6deg) translateY(10px); }
            .fan-day {
                font-size: 10px;
                font-weight: 700;
                color: #D9483B;
                margin-bottom: 3px;
                letter-spacing: 0.05em;
            }
            .fan-icon { font-size: 20px; margin-bottom: 3px; }
            .fan-name { font-size: 12.5px; font-weight: 700; color: #1E1B1E; }
            .fan-desc { font-size: 10.5px; color: #6B5B5E; margin-top: 2px; }
        </style>
        </head>
        <body>
            <div class="stage">
                <div class="star" style="top:14%;left:8%;animation-delay:0.2s;">✦</div>
                <div class="star" style="top:22%;right:10%;animation-delay:1.1s;">✦</div>
                <div class="star" style="bottom:36%;left:14%;animation-delay:1.9s;">✦</div>
                <div class="star" style="bottom:34%;right:14%;animation-delay:0.6s;">✦</div>

                <div class="top-meta">
                    <span class="pill-tag">( <b>PASCAL VOC 2007</b> )</span>
                    <span class="pill-tag">VISIONDETECT ✦ <b>SOFT STUDIO</b></span>
                    <span class="pill-tag">( <b>YOLOv8n + MobileNetV2</b> )</span>
                </div>

                <div class="headline-zone">
                    <div class="hero-title">Vision <span class="starburst">✳</span> Detect</div>
                    <div class="hero-sub">Real-time object detection with a touch of <em>everyday magic</em></div>
                </div>

                <div class="crosshair-line">
                    <span>+</span><div class="line"></div><span>( 5-STAGE VISION PIPELINE )</span><div class="line"></div><span>+</span>
                </div>

                <div class="fan-row">
                    <div class="fan-card c0">
                        <div class="fan-day">( 01 )</div>
                        <div class="fan-icon">⚡</div>
                        <div class="fan-name">YOLOv8n</div>
                        <div class="fan-desc">70.5% mAP@50</div>
                    </div>
                    <div class="fan-card c1">
                        <div class="fan-day">( 02 )</div>
                        <div class="fan-icon">🖼️</div>
                        <div class="fan-name">Image Scan</div>
                        <div class="fan-desc">Boxes + Labels</div>
                    </div>
                    <div class="fan-card c2">
                        <div class="fan-day">( 03 )</div>
                        <div class="fan-icon">📹</div>
                        <div class="fan-name">Live Vision</div>
                        <div class="fan-desc">Cloud &amp; Local Cam</div>
                    </div>
                    <div class="fan-card c3">
                        <div class="fan-day">( 04 )</div>
                        <div class="fan-icon">🎬</div>
                        <div class="fan-name">Video Studio</div>
                        <div class="fan-desc">Frame Export</div>
                    </div>
                    <div class="fan-card c4">
                        <div class="fan-day">( 05 )</div>
                        <div class="fan-icon">🧠</div>
                        <div class="fan-name">MobileNetV2</div>
                        <div class="fan-desc">62.3% Micro F1</div>
                    </div>
                </div>
            </div>
        </body>
        </html>
        """,
        height=315,
    )


def render_roaming_character() -> None:
    """Render an animated Cyber-Owl character that smoothly roams around the webpage."""
    st.markdown(
        """
        <style>
        .roaming-owl {
            position: fixed;
            z-index: 9998;
            pointer-events: none;
            display: flex;
            flex-direction: column;
            align-items: center;
            animation: roamAroundPage 28s ease-in-out infinite;
        }
        .roam-tag {
            margin-top: 2px;
            padding: 2px 8px;
            border-radius: 999px;
            background: rgba(255, 255, 255, 0.92);
            border: 1px solid #F2B8B0;
            color: #D9483B;
            font-size: 10px;
            font-weight: 700;
            box-shadow: 0 4px 10px rgba(232, 93, 74, 0.15);
            white-space: nowrap;
        }
        .owl-flutter {
            animation: flutter 2.2s ease-in-out infinite;
            filter: drop-shadow(0 8px 14px rgba(232, 93, 74, 0.22));
        }
        @keyframes flutter {
            0%, 100% { transform: translateY(0px) rotate(-3deg); }
            50% { transform: translateY(-7px) rotate(3deg); }
        }
        @keyframes roamAroundPage {
            0%   { top: 14%; left: 86%; }
            20%  { top: 24%; left: 68%; }
            42%  { top: 72%; left: 82%; }
            65%  { top: 78%; left: 26%; }
            82%  { top: 34%; left: 24%; }
            100% { top: 14%; left: 86%; }
        }
        </style>
        <div class="roaming-owl">
            <div class="owl-flutter">
                <svg width="62" height="58" viewBox="0 0 130 120" fill="none" xmlns="http://www.w3.org/2000/svg">
                    <ellipse cx="65" cy="72" rx="36" ry="36" fill="#FFFFFF" stroke="#E85D4A" stroke-width="3.5"/>
                    <path d="M34 42 L22 14 L48 32 Z" fill="#FFE4DF" stroke="#E85D4A" stroke-width="3"/>
                    <path d="M96 42 L108 14 L82 32 Z" fill="#FFE4DF" stroke="#E85D4A" stroke-width="3"/>
                    <ellipse cx="65" cy="86" rx="20" ry="16" fill="#FFF1EE"/>
                    <rect x="28" y="42" width="32" height="24" rx="10" fill="#1E1B1E" stroke="#E85D4A" stroke-width="3"/>
                    <rect x="70" y="42" width="32" height="24" rx="10" fill="#1E1B1E" stroke="#E85D4A" stroke-width="3"/>
                    <line x1="60" y1="53" x2="70" y2="53" stroke="#E85D4A" stroke-width="3"/>
                    <circle cx="44" cy="54" r="6" fill="#FF7A59"/>
                    <circle cx="86" cy="54" r="6" fill="#FF7A59"/>
                    <circle cx="46" cy="52" r="2" fill="#FFFFFF"/>
                    <circle cx="88" cy="52" r="2" fill="#FFFFFF"/>
                    <polygon points="65,61 59,70 71,70" fill="#F59E0B"/>
                    <path d="M27 68 C14 74, 16 92, 30 94" stroke="#E85D4A" stroke-width="3" stroke-linecap="round"/>
                    <path d="M103 68 C116 74, 114 92, 100 94" stroke="#E85D4A" stroke-width="3" stroke-linecap="round"/>
                </svg>
            </div>
            <div class="roam-tag">🦉 Scanning...</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_animated_mode_illustration(mode: str) -> None:
    """Render a soft blush-cream empty-state card."""
    if mode == "image":
        title = "( Image Analysis ) Upload a photo to inspect"
        subtitle = "Supports JPG, JPEG, PNG • Runs YOLOv8n localization & MobileNetV2 classification"
        icon = "🖼️"
    elif mode == "webcam":
        title = "( Live Camera ) Ready to capture"
        subtitle = "Use Browser Camera on Streamlit Cloud, or Local OpenCV Stream on localhost"
        icon = "📹"
    else:
        title = "( Video Studio ) Upload a clip to process"
        subtitle = "Supports MP4, AVI, MOV • Preserves resolution & exports annotated MP4"
        icon = "🎬"

    st.markdown(
        f"""
        <div style="display:flex;align-items:center;gap:16px;padding:18px 22px;border-radius:16px;
                    background:#FFFFFF;border:1px dashed #E8998D;margin-top:8px;
                    box-shadow:0 4px 14px rgba(232,93,74,0.06);">
            <div style="font-size:2rem;line-height:1;">{icon}</div>
            <div>
                <div style="font-size:1rem;font-weight:700;color:#1E1B1E;">{title}</div>
                <div style="font-size:0.86rem;color:#6B5B5E;margin-top:3px;">{subtitle}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
