import streamlit as st


EXAMPLE_TOPICS = (
    "The future of AI jobs in India",
    "How climate tech is reshaping cities",
    "Recent advances in battery storage",
)


def set_topic(topic):
    st.session_state.topic_input = topic


def set_theme(theme):
    st.session_state.theme = theme


def clear_research():
    st.session_state.research_result = None
    st.session_state.research_topic = ""
    st.session_state.topic_input = ""


def render_sidebar():
    with st.sidebar:
        st.markdown(
            """
            <div class="brand" aria-label="Atlas Research home">
                <div class="brand__mark">A</div>
                <div><strong>ATLAS</strong><span>Research intelligence</span></div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown('<p class="sidebar-label">Appearance</p>', unsafe_allow_html=True)
        theme_label = "Switch to light mode" if st.session_state.theme == "dark" else "Switch to dark mode"
        theme_icon = "☼" if st.session_state.theme == "dark" else "☾"
        next_theme = "light" if st.session_state.theme == "dark" else "dark"
        st.button(
            f"{theme_icon}  {theme_label}",
            key="theme_toggle",
            on_click=set_theme,
            args=(next_theme,),
            use_container_width=True,
        )

        st.markdown('<p class="sidebar-label">Try an example</p>', unsafe_allow_html=True)
        for index, topic in enumerate(EXAMPLE_TOPICS):
            st.button(
                topic,
                key=f"example_{index}",
                on_click=set_topic,
                args=(topic,),
                use_container_width=True,
            )

        if st.session_state.research_result:
            st.markdown('<p class="sidebar-label">Workspace</p>', unsafe_allow_html=True)
            st.button(
                "＋  New research",
                key="clear_research",
                on_click=clear_research,
                use_container_width=True,
            )

        st.markdown(
            """
            <div class="sidebar-note">
                <span class="sidebar-note__dot"></span>
                <div><strong>Four-stage pipeline</strong>
                <p>Search → Read → Write → Review</p></div>
            </div>
            <div class="sidebar-footer">ATLAS · MULTI-AGENT SYSTEM</div>
            """,
            unsafe_allow_html=True,
        )
