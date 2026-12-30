"""Editorial hero, stylized mascot character, and tilted showcase cards inspired by Goated Advent."""

from __future__ import annotations

import streamlit as st
import streamlit.components.v1 as components


def render_editorial_hero(theme_mode: str = "Heat") -> None:
    """Render a dramatic editorial hero with overlapping mascot, floating CV tiles, and arched card fan."""
    is_heat = theme_mode == "Heat"
    accent = "#F04E37" if is_heat else "#38BDF8"
    accent_soft = "#FF7A59" if is_heat else "#818CF8"
    glow_rgb = "240, 78, 55" if is_heat else "56, 189, 248"
    bg_base = "#0D0A0B" if is_heat else "#090F1A"
    band_bg = "#2A0D0A" if is_heat else "#0F223A"
    goggle_color = "#FF6B4A" if is_heat else "#38BDF8"

    components.html(
        f"""
        <!DOCTYPE html>
        <html>
        <head>
        <link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
        <style>
            * {{ box-sizing: border-box; margin: 0; padding: 0; }}
            body {{
                background: transparent;
                font-family: 'Plus Jakarta Sans', system-ui, sans-serif;
                overflow: hidden;
            }}
            .stage {{
                position: relative;
                border-radius: 24px;
                background:
                    radial-gradient(ellipse 65% 55% at 50% 38%, rgba({glow_rgb}, 0.34), transparent 72%),
                    linear-gradient(180deg, {bg_base} 0%, #140D0E 78%, {band_bg} 100%);
                border: 1px solid rgba({glow_rgb}, 0.28);
                padding: 24px 28px 26px 28px;
                color: #FFFFFF;
                overflow: hidden;
                box-shadow: 0 20px 50px rgba(0, 0, 0, 0.55);
            }}
            /* Subtle twinkling 4-point stars */
            .star {{
                position: absolute;
                color: {accent_soft};
                font-size: 14px;
                opacity: 0.7;
                animation: twinkle 3s ease-in-out infinite;
                pointer-events: none;
            }}
            @keyframes twinkle {{
                0%, 100% {{ transform: scale(0.85) rotate(0deg); opacity: 0.35; }}
                50% {{ transform: scale(1.25) rotate(18deg); opacity: 0.95; }}
            }}

            .top-meta {{
                display: flex;
                justify-content: space-between;
                align-items: center;
                font-size: 11.5px;
                color: rgba(255, 255, 255, 0.72);
                letter-spacing: 0.04em;
                margin-bottom: 10px;
            }}
            .pill-tag {{
                padding: 4px 12px;
                border-radius: 999px;
                background: rgba(255, 255, 255, 0.07);
                border: 1px solid rgba(255, 255, 255, 0.14);
                font-weight: 600;
            }}
            .pill-tag b {{ color: {accent_soft}; }}

            /* Editorial Headline + Overlapping Mascot */
            .headline-zone {{
                position: relative;
                text-align: center;
                padding: 6px 0 4px 0;
            }}
            .hero-title {{
                font-family: 'Instrument Serif', Georgia, serif;
                font-style: italic;
                font-size: 54px;
                line-height: 0.98;
                font-weight: 400;
                letter-spacing: -0.02em;
                color: #FFFFFF;
                position: relative;
                z-index: 2;
            }}
            .hero-title .starburst {{
                display: inline-block;
                color: {accent};
                font-style: normal;
                margin: 0 6px;
                animation: spinStar 12s linear infinite;
            }}
            @keyframes spinStar {{
                from {{ transform: rotate(0deg); }}
                to {{ transform: rotate(360deg); }}
            }}
            .hero-sub {{
                margin-top: 8px;
                font-size: 13.5px;
                color: rgba(255, 255, 255, 0.75);
                font-weight: 500;
            }}
            .hero-sub em {{
                font-family: 'Instrument Serif', Georgia, serif;
                font-style: italic;
                font-size: 17px;
                color: {accent_soft};
            }}

            /* Floating 3D-style CV Tool Tiles */
            .mascot-stage {{
                position: relative;
                display: flex;
                align-items: center;
                justify-content: center;
                margin: 8px auto 10px auto;
                height: 126px;
            }}
            .float-tile {{
                position: absolute;
                width: 46px;
                height: 46px;
                border-radius: 12px;
                background: linear-gradient(145deg, #241C1E, #120E0F);
                border: 1px solid rgba({glow_rgb}, 0.45);
                box-shadow: 0 10px 20px rgba(0, 0, 0, 0.45);
                display: flex;
                flex-direction: column;
                align-items: center;
                justify-content: center;
                font-size: 10px;
                font-weight: 800;
                color: #FFFFFF;
                animation: floatTile 4.2s ease-in-out infinite;
            }}
            .float-tile span {{ font-size: 15px; margin-bottom: 1px; }}
            .t1 {{ left: 14%; top: 10px; transform: rotate(-12deg); animation-delay: 0s; }}
            .t2 {{ left: 26%; bottom: 8px; transform: rotate(8deg); animation-delay: 0.7s; }}
            .t3 {{ right: 26%; bottom: 8px; transform: rotate(-9deg); animation-delay: 1.2s; }}
            .t4 {{ right: 14%; top: 10px; transform: rotate(13deg); animation-delay: 1.8s; }}
            @keyframes floatTile {{
                0%, 100% {{ transform: translateY(0px) rotate(-6deg); }}
                50% {{ transform: translateY(-8px) rotate(6deg); }}
            }}

            .owl-wrap {{
                position: relative;
                z-index: 3;
                animation: owlBob 3.6s ease-in-out infinite;
            }}
            @keyframes owlBob {{
                0%, 100% {{ transform: translateY(0px); }}
                50% {{ transform: translateY(-6px); }}
            }}
            .orbit-ring {{
                position: absolute;
                width: 150px;
                height: 150px;
                border-radius: 50%;
                border: 1px dashed rgba({glow_rgb}, 0.45);
                animation: spinStar 14s linear infinite;
                pointer-events: none;
            }}
            .orbit-dot {{
                position: absolute;
                top: -4px;
                left: 50%;
                width: 8px;
                height: 8px;
                border-radius: 50%;
                background: {accent};
                box-shadow: 0 0 10px {accent};
            }}

            /* Crosshair Hairline Divider (+ --- +) */
            .crosshair-line {{
                display: flex;
                align-items: center;
                gap: 10px;
                margin: 8px 0 14px 0;
                color: rgba(255, 255, 255, 0.42);
                font-size: 13px;
                font-family: monospace;
            }}
            .crosshair-line .line {{
                flex: 1;
                height: 1px;
                background: linear-gradient(90deg, transparent, rgba(255,255,255,0.22), transparent);
            }}

            /* Arched / Tilted Feature Card Fan */
            .fan-row {{
                display: flex;
                justify-content: center;
                align-items: flex-end;
                gap: 14px;
                padding-top: 6px;
            }}
            .fan-card {{
                width: 175px;
                padding: 13px 14px;
                border-radius: 16px;
                background: linear-gradient(160deg, rgba(255, 255, 255, 0.10), rgba(255, 255, 255, 0.03));
                border: 1px solid rgba(255, 255, 255, 0.16);
                backdrop-filter: blur(10px);
                text-align: center;
                transition: transform 0.25s ease, border-color 0.25s ease, box-shadow 0.25s ease;
                cursor: pointer;
            }}
            .fan-card:hover {{
                transform: translateY(-8px) scale(1.04) !important;
                border-color: {accent};
                box-shadow: 0 14px 28px rgba({glow_rgb}, 0.28);
            }}
            .fan-card.c1 {{ transform: rotate(-4deg) translateY(8px); }}
            .fan-card.c2 {{
                transform: translateY(-4px);
                background: linear-gradient(160deg, rgba({glow_rgb}, 0.26), rgba(20, 14, 16, 0.9));
                border-color: rgba({glow_rgb}, 0.6);
            }}
            .fan-card.c3 {{ transform: rotate(4deg) translateY(8px); }}
            .fan-card.c4 {{ transform: rotate(7deg) translateY(14px); }}
            .fan-card.c0 {{ transform: rotate(-7deg) translateY(14px); }}
            .fan-day {{
                display: inline-block;
                font-size: 10px;
                font-weight: 700;
                color: {accent_soft};
                margin-bottom: 4px;
                letter-spacing: 0.05em;
            }}
            .fan-icon {{ font-size: 22px; margin-bottom: 4px; }}
            .fan-name {{ font-size: 13px; font-weight: 700; color: #FFFFFF; }}
            .fan-desc {{ font-size: 10.5px; color: rgba(255,255,255,0.65); margin-top: 2px; }}
        </style>
        </head>
        <body>
            <div class="stage">
                <div class="star" style="top:14%;left:8%;animation-delay:0.2s;">✦</div>
                <div class="star" style="top:22%;right:10%;animation-delay:1.1s;">✦</div>
                <div class="star" style="bottom:36%;left:18%;animation-delay:1.9s;">✦</div>
                <div class="star" style="bottom:34%;right:17%;animation-delay:0.6s;">✦</div>

                <div class="top-meta">
                    <span class="pill-tag">( <b>PASCAL VOC 2007</b> )</span>
                    <span class="pill-tag">VISIONDETECT ✦ <b>20 CLASSES</b></span>
                    <span class="pill-tag">( <b>YOLOv8n + MobileNetV2</b> )</span>
                </div>

                <div class="headline-zone">
                    <div class="hero-title">Vision <span class="starburst">✳</span> Detect</div>
                    <div class="hero-sub">Real-time object detection with a touch of <em>everyday magic</em></div>
                </div>

                <div class="mascot-stage">
                    <div class="orbit-ring"><div class="orbit-dot"></div></div>
                    <div class="float-tile t1"><span>📦</span>YOLO</div>
                    <div class="float-tile t2"><span>🧠</span>MNet</div>
                    <div class="float-tile t3"><span>🎯</span>0.25</div>
                    <div class="float-tile t4"><span>⚡</span>CV2</div>

                    <!-- Stylized Cyber-Owl Vision Mascot with Glowing Goggles -->
                    <div class="owl-wrap">
                        <svg width="130" height="120" viewBox="0 0 130 120" fill="none" xmlns="http://www.w3.org/2000/svg">
                            <!-- Body -->
                            <ellipse cx="65" cy="72" rx="38" ry="38" fill="#23191B" stroke="{accent_soft}" stroke-width="2.2"/>
                            <!-- Ear tufts (breaking silhouette like horns) -->
                            <path d="M34 42 L22 14 L48 32 Z" fill="#2E2022" stroke="{accent}" stroke-width="2"/>
                            <path d="M96 42 L108 14 L82 32 Z" fill="#2E2022" stroke="{accent}" stroke-width="2"/>
                            <!-- Chest feathers -->
                            <ellipse cx="65" cy="86" rx="22" ry="18" fill="#322326"/>
                            <!-- Cyber Goggles Frame -->
                            <rect x="28" y="42" width="32" height="24" rx="10" fill="#0F0B0C" stroke="{goggle_color}" stroke-width="2.5"/>
                            <rect x="70" y="42" width="32" height="24" rx="10" fill="#0F0B0C" stroke="{goggle_color}" stroke-width="2.5"/>
                            <line x1="60" y1="53" x2="70" y2="53" stroke="{goggle_color}" stroke-width="3"/>
                            <!-- Glowing Eyes -->
                            <circle cx="44" cy="54" r="6" fill="{goggle_color}"/>
                            <circle cx="86" cy="54" r="6" fill="{goggle_color}"/>
                            <circle cx="46" cy="52" r="2" fill="#FFFFFF"/>
                            <circle cx="88" cy="52" r="2" fill="#FFFFFF"/>
                            <!-- Beak -->
                            <polygon points="65,61 59,70 71,70" fill="#F59E0B"/>
                            <!-- Little wings -->
                            <path d="M27 68 C16 74, 18 92, 30 94" stroke="{accent_soft}" stroke-width="2.5" stroke-linecap="round"/>
                            <path d="M103 68 C114 74, 112 92, 100 94" stroke="{accent_soft}" stroke-width="2.5" stroke-linecap="round"/>
                        </svg>
                    </div>
                </div>

                <div class="crosshair-line">
                    <span>+</span><div class="line"></div><span>( SELECT A MODE BELOW )</span><div class="line"></div><span>+</span>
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
        height=445,
    )


def render_animated_mode_illustration(mode: str, theme_mode: str = "Heat") -> None:
    """Render a styled editorial empty-state card matching Heat/Chill theme."""
    accent = "#F04E37" if theme_mode == "Heat" else "#38BDF8"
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
                    background:rgba(255,255,255,0.04);border:1px dashed {accent};margin-top:8px;">
            <div style="font-size:2rem;line-height:1;">{icon}</div>
            <div>
                <div style="font-size:1rem;font-weight:700;color:#FFFFFF;">{title}</div>
                <div style="font-size:0.86rem;color:rgba(255,255,255,0.68);margin-top:3px;">{subtitle}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_floating_guide_mascot(
    section: str,
    guide_message: str,
    theme_mode: str = "Heat",
) -> None:
    """Render an interactive floating Cyber-Owl guide character with a live speech bubble."""
    is_heat = theme_mode == "Heat"
    accent = "#F04E37" if is_heat else "#38BDF8"
    accent_soft = "#FF7A59" if is_heat else "#818CF8"
    glow = "rgba(240, 78, 55, 0.35)" if is_heat else "rgba(56, 189, 248, 0.35)"

    st.markdown(
        f"""
        <style>
        .guide-dock {{
            position: fixed;
            bottom: 22px;
            right: 22px;
            z-index: 9999;
            display: flex;
            align-items: flex-end;
            gap: 12px;
            pointer-events: none;
        }}
        .guide-bubble {{
            pointer-events: auto;
            max-width: 260px;
            padding: 11px 14px;
            border-radius: 16px 16px 4px 16px;
            background: rgba(18, 14, 16, 0.92);
            border: 1px solid {accent};
            box-shadow: 0 10px 28px rgba(0,0,0,0.45), 0 0 16px {glow};
            color: #FFFFFF;
            font-size: 12.5px;
            line-height: 1.4;
            backdrop-filter: blur(10px);
            animation: guideSlide 0.45s ease-out;
        }}
        .guide-title {{
            font-size: 10.5px;
            font-weight: 800;
            text-transform: uppercase;
            letter-spacing: 0.06em;
            color: {accent_soft};
            margin-bottom: 3px;
        }}
        .guide-avatar {{
            pointer-events: auto;
            width: 58px;
            height: 58px;
            border-radius: 50%;
            background: linear-gradient(145deg, #24191C, #120D0E);
            border: 2px solid {accent};
            box-shadow: 0 8px 22px {glow};
            display: flex;
            align-items: center;
            justify-content: center;
            animation: guideBob 3s ease-in-out infinite;
        }}
        @keyframes guideBob {{
            0%, 100% {{ transform: translateY(0px); }}
            50% {{ transform: translateY(-7px); }}
        }}
        @keyframes guideSlide {{
            from {{ opacity: 0; transform: translateY(10px); }}
            to {{ opacity: 1; transform: translateY(0px); }}
        }}
        </style>
        <div class="guide-dock">
            <div class="guide-bubble">
                <div class="guide-title">🦉 Vee • {section} Guide</div>
                <div>{guide_message}</div>
            </div>
            <div class="guide-avatar" title="Vee the Vision Guide">
                <svg width="40" height="40" viewBox="0 0 130 120" fill="none" xmlns="http://www.w3.org/2000/svg">
                    <ellipse cx="65" cy="70" rx="36" ry="36" fill="#23191B" stroke="{accent_soft}" stroke-width="3"/>
                    <path d="M34 42 L22 14 L48 32 Z" fill="#2E2022" stroke="{accent}" stroke-width="2.5"/>
                    <path d="M96 42 L108 14 L82 32 Z" fill="#2E2022" stroke="{accent}" stroke-width="2.5"/>
                    <rect x="28" y="42" width="32" height="24" rx="10" fill="#0F0B0C" stroke="{accent}" stroke-width="3"/>
                    <rect x="70" y="42" width="32" height="24" rx="10" fill="#0F0B0C" stroke="{accent}" stroke-width="3"/>
                    <circle cx="44" cy="54" r="6" fill="{accent}"/>
                    <circle cx="86" cy="54" r="6" fill="{accent}"/>
                    <polygon points="65,61 59,70 71,70" fill="#F59E0B"/>
                </svg>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
