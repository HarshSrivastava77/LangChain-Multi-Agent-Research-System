"""Shared card components for the Streamlit presentation layer."""

import streamlit as st

from ui.helpers import safe_text


def status_card(title, content):
    st.markdown(
        f"""
        <article class="status-card">
            <h3>{safe_text(title)}</h3>
            <p>{safe_text(content)}</p>
        </article>
        """,
        unsafe_allow_html=True,
    )
