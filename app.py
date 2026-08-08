import streamlit as st

from src.pipelines.pipeline import run_research_pipeline
from ui.helpers import initialize_session_state, load_css
from ui.layout import (
    render_agent_activity,
    render_agent_roster,
    render_empty_state,
    render_hero,
    render_research_form,
    render_results_header,
)
from ui.report import render_results
from ui.sidebar import render_sidebar


st.set_page_config(
    page_title="Atlas | Multi-Agent Research",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded",
)

initialize_session_state()
render_sidebar()
load_css(st.session_state.theme)

render_hero()
render_agent_roster()

topic, submitted = render_research_form()

if submitted:
    clean_topic = topic.strip()

    if not clean_topic:
        st.warning("Enter a research topic before starting the pipeline.", icon="⚠️")
    else:
        activity = st.empty()
        render_agent_activity(activity, "working")

        try:
            with st.spinner("The agent team is researching, reading, writing, and reviewing…"):
                result = run_research_pipeline(clean_topic)
        except Exception as error:
            render_agent_activity(activity, "error")
            st.error(
                "The research pipeline could not complete. Check your API keys and "
                f"connection, then try again.\n\nTechnical details: {error}",
                icon="🚨",
            )
        else:
            st.session_state.research_result = result
            st.session_state.research_topic = clean_topic
            st.session_state.research_completed = True
            st.rerun()

if st.session_state.pop("research_completed", False):
    st.success("Research complete. All four collaborators finished their work.", icon="✅")

if st.session_state.research_result:
    render_results_header(st.session_state.research_topic)
    render_results(st.session_state.research_result)
else:
    render_empty_state()
