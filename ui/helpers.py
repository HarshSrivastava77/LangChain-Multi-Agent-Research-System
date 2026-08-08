from html import escape
from pathlib import Path

import streamlit as st


THEMES = {"light", "dark"}


def initialize_session_state():
    defaults = {
        "theme": "dark",
        "research_result": None,
        "research_topic": "",
        "topic_input": "",
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def load_css(theme):
    project_root = Path(__file__).resolve().parent.parent
    css_path = project_root / "assets" / "style.css"

    if not css_path.is_file():
        st.error(f"CSS file not found: {css_path}")
        return

    safe_theme = theme if theme in THEMES else "dark"
    css = css_path.read_text(encoding="utf-8")
    st.html(
        f'<style>{css}</style><div id="theme-marker" data-theme="{safe_theme}"></div>'
    )


def safe_text(value):
    return escape(str(value))
