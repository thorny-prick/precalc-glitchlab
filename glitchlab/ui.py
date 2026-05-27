"""UI helpers and CSS for the glitchcore Streamlit style."""

from __future__ import annotations

import streamlit as st


def inject_css() -> None:
    st.markdown(
        """
        <style>
        :root {
            --bg: #070712;
            --panel: rgba(18, 20, 42, 0.82);
            --panel-2: rgba(25, 12, 43, 0.78);
            --cyan: #00f5ff;
            --pink: #ff2bd6;
            --violet: #9b5cff;
            --lime: #b6ff6a;
            --text: #f5f7ff;
            --muted: #aeb4d6;
        }
        .stApp {
            background:
                radial-gradient(circle at 15% 10%, rgba(255, 43, 214, 0.14), transparent 28%),
                radial-gradient(circle at 88% 18%, rgba(0, 245, 255, 0.12), transparent 30%),
                linear-gradient(135deg, #060611 0%, #10051f 50%, #050816 100%);
            color: var(--text);
        }
        section[data-testid="stSidebar"] {
            background: linear-gradient(180deg, rgba(8,10,24,0.97), rgba(22,8,34,0.97));
            border-right: 1px solid rgba(0,245,255,0.25);
        }
        .glitch-title {
            position: relative;
            font-size: clamp(2.2rem, 6vw, 4.7rem);
            font-weight: 900;
            letter-spacing: 0.04em;
            text-transform: uppercase;
            color: #f8fbff;
            text-shadow: 0 0 12px rgba(0,245,255,.85), 0 0 28px rgba(255,43,214,.45);
            margin-bottom: 0.25rem;
        }
        .glitch-title:before,
        .glitch-title:after {
            content: attr(data-text);
            position: absolute;
            left: 0;
            top: 0;
            width: 100%;
            overflow: hidden;
            opacity: 0.75;
        }
        .glitch-title:before {
            color: var(--cyan);
            transform: translate(2px, -1px);
            clip-path: inset(0 0 55% 0);
            animation: glitchShift 3.2s infinite linear alternate-reverse;
        }
        .glitch-title:after {
            color: var(--pink);
            transform: translate(-2px, 1px);
            clip-path: inset(55% 0 0 0);
            animation: glitchShift 2.6s infinite linear alternate;
        }
        @keyframes glitchShift {
            0% { transform: translate(1px, 0); }
            20% { transform: translate(-2px, 1px); }
            40% { transform: translate(2px, -1px); }
            60% { transform: translate(-1px, 2px); }
            100% { transform: translate(1px, -1px); }
        }
        .subline {
            color: var(--muted);
            font-size: 1.05rem;
            margin-bottom: 1.2rem;
        }
        .neon-card {
            background: linear-gradient(145deg, rgba(18,20,42,0.92), rgba(22,9,37,0.82));
            border: 1px solid rgba(0,245,255,0.22);
            box-shadow: 0 0 22px rgba(0,245,255,0.07), inset 0 0 18px rgba(255,43,214,0.04);
            border-radius: 18px;
            padding: 1.05rem 1.15rem;
            margin: 0.75rem 0;
        }
        .terminal {
            font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
            background: rgba(0,0,0,.38);
            border: 1px solid rgba(182,255,106,.25);
            border-radius: 14px;
            color: #c9ff9e;
            padding: 0.9rem;
            box-shadow: inset 0 0 25px rgba(182,255,106,.04);
        }
        .tag {
            display: inline-block;
            padding: .22rem .55rem;
            border-radius: 999px;
            border: 1px solid rgba(255,255,255,.16);
            margin: .15rem .2rem .15rem 0;
            background: rgba(155,92,255,.16);
            color: #f6f0ff;
            font-size: .82rem;
        }
        .metric-card {
            background: rgba(255,255,255,.045);
            border: 1px solid rgba(255,255,255,.08);
            border-radius: 16px;
            padding: .9rem;
        }
        div[data-testid="stButton"] > button {
            border-radius: 999px;
            border: 1px solid rgba(0,245,255,.35);
            background: linear-gradient(90deg, rgba(0,245,255,.14), rgba(255,43,214,.13));
            color: white;
        }
        div[data-testid="stButton"] > button:hover {
            border-color: rgba(255,43,214,.65);
            box-shadow: 0 0 18px rgba(255,43,214,.18);
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def glitch_header(title: str = "PreCalc GlitchLab", subtitle: str = "Neon math command center for surviving precalculus.") -> None:
    st.markdown(f'<div class="glitch-title" data-text="{title}">{title}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="subline">{subtitle}</div>', unsafe_allow_html=True)


def card(title: str, body: str) -> None:
    st.markdown(f'<div class="neon-card"><h3>{title}</h3><p>{body}</p></div>', unsafe_allow_html=True)


def terminal(lines: list[str]) -> None:
    joined = "<br>".join([f"&gt; {line}" for line in lines])
    st.markdown(f'<div class="terminal">{joined}</div>', unsafe_allow_html=True)


def tags(items: list[str]) -> None:
    html = "".join([f'<span class="tag">{item}</span>' for item in items])
    st.markdown(html, unsafe_allow_html=True)
