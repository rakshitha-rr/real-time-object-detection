"""Soft editorial hero, roaming Mochi character, and UI illustrations for AuraLens."""

from __future__ import annotations

from urllib.parse import quote

import streamlit as st
import streamlit.components.v1 as components


def render_editorial_hero() -> None:
    """Render a soft blush-cream editorial hero for AuraLens with arched tilted cards."""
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
                    <span class="pill-tag">AURALENS ✦ <b>SOFT STUDIO</b></span>
                    <span class="pill-tag">( <b>YOLOv8n + MobileNetV2</b> )</span>
                </div>

                <div class="headline-zone">
                    <div class="hero-title">Aura <span class="starburst">✳</span> Lens</div>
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


def render_roaming_character(user_name: str | None = None, user_email: str | None = None) -> None:
    """Render 'Mochi' the floating Star-Sprite roaming the webpage with fun rotating messages.

    Clicking Mochi triggers ?celebrate=1 to launch a celebration shower (balloons + snow).
    """
    greeting = f"Hi, {user_name}! ✨" if user_name else "Hi there! Sign in above ✨"
    msg2 = "Touch me for a celebration! 🎉"
    msg3 = "YOLOv8n is scanning live! 👀"
    msg4 = f"You're doing great{', ' + user_name if user_name else ''}! 🌟"

    query_parts = ["celebrate=1"]
    if user_name:
        query_parts.append(f"uname={quote(user_name)}")
    if user_email:
        query_parts.append(f"uemail={quote(user_email)}")
    href = "?" + "&".join(query_parts)

    st.markdown(
        f"""
        <style>
        .mochi-roam {{
            position: fixed;
            z-index: 9998;
            display: flex;
            flex-direction: column;
            align-items: center;
            text-decoration: none !important;
            cursor: pointer;
            animation: mochiFlight 30s ease-in-out infinite;
        }}
        .mochi-roam:hover .mochi-body {{
            transform: scale(1.14) rotate(6deg);
            filter: drop-shadow(0 12px 22px rgba(232, 93, 74, 0.35));
        }}
        .mochi-body {{
            transition: transform 0.25s ease, filter 0.25s ease;
            animation: mochiBob 2.4s ease-in-out infinite;
            filter: drop-shadow(0 8px 16px rgba(232, 93, 74, 0.22));
        }}
        .mochi-bubble {{
            position: relative;
            min-width: 170px;
            max-width: 210px;
            height: 36px;
            margin-bottom: 4px;
            padding: 6px 12px;
            border-radius: 999px;
            background: rgba(255, 255, 255, 0.96);
            border: 1.5px solid #F0A89E;
            box-shadow: 0 6px 16px rgba(232, 93, 74, 0.16);
            color: #9F2D20;
            font-size: 11px;
            font-weight: 700;
            display: flex;
            align-items: center;
            justify-content: center;
            text-align: center;
            overflow: hidden;
        }}
        .m-msg {{
            position: absolute;
            width: 100%;
            padding: 0 8px;
            opacity: 0;
            animation: msgCycle 16s infinite;
            white-space: nowrap;
            overflow: hidden;
            text-overflow: ellipsis;
        }}
        .m1 {{ animation-delay: 0s; }}
        .m2 {{ animation-delay: 4s; }}
        .m3 {{ animation-delay: 8s; }}
        .m4 {{ animation-delay: 12s; }}

        @keyframes msgCycle {{
            0%, 22% {{ opacity: 1; transform: translateY(0px); }}
            25%, 97% {{ opacity: 0; transform: translateY(-6px); }}
            100% {{ opacity: 0; }}
        }}
        @keyframes mochiBob {{
            0%, 100% {{ transform: translateY(0px); }}
            50% {{ transform: translateY(-8px); }}
        }}
        @keyframes mochiFlight {{
            0%   {{ top: 14%; left: 82%; }}
            20%  {{ top: 26%; left: 62%; }}
            42%  {{ top: 70%; left: 80%; }}
            65%  {{ top: 76%; left: 26%; }}
            84%  {{ top: 32%; left: 24%; }}
            100% {{ top: 14%; left: 82%; }}
        }}
        </style>
        <a class="mochi-roam" href="{href}" target="_self" title="Click Mochi for a celebration shower!">
            <div class="mochi-bubble">
                <span class="m-msg m1">{greeting}</span>
                <span class="m-msg m2">{msg2}</span>
                <span class="m-msg m3">{msg3}</span>
                <span class="m-msg m4">{msg4}</span>
            </div>
            <div class="mochi-body">
                <svg width="58" height="58" viewBox="0 0 100 100" fill="none" xmlns="http://www.w3.org/2000/svg">
                    <!-- Outer dashed orbital ring -->
                    <circle cx="50" cy="50" r="42" stroke="#E85D4A" stroke-width="2.5" stroke-dasharray="8 6" opacity="0.8"/>
                    <!-- Soft inner disc -->
                    <circle cx="50" cy="50" r="30" fill="#FFFFFF" stroke="#F2B8B0" stroke-width="2"/>
                    <!-- 4-point editorial starburst symbol -->
                    <path d="M50 22 L56 44 L78 50 L56 56 L50 78 L44 56 L22 50 L44 44 Z" fill="url(#symGrad)"/>
                    <!-- Center precision dot -->
                    <circle cx="50" cy="50" r="5" fill="#FFFFFF"/>
                    <defs>
                        <linearGradient id="symGrad" x1="22" y1="22" x2="78" y2="78" gradientUnits="userSpaceOnUse">
                            <stop offset="0%" stop-color="#E85D4A"/>
                            <stop offset="100%" stop-color="#F59E0B"/>
                        </linearGradient>
                    </defs>
                </svg>
            </div>
        </a>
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
