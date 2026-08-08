import streamlit as st


RESULT_TABS = (
    ("Search findings", "search_results", "Scout", "Initial web research and source discovery."),
    ("Source notes", "scraped_content", "Sift", "Detailed context extracted from relevant pages."),
    ("Final report", "report", "Quill", "A structured synthesis of the research evidence."),
    ("Quality review", "feedback", "Lens", "An independent critique of the completed report."),
)


def render_results(result):
    tabs = st.tabs([item[0] for item in RESULT_TABS])

    for tab, (_, key, agent, description) in zip(tabs, RESULT_TABS):
        with tab:
            st.markdown(
                f"""
                <div class="result-meta">
                    <span class="result-meta__agent">{agent}</span>
                    <span>{description}</span>
                </div>
                """,
                unsafe_allow_html=True,
            )
            content = result.get(key) or "No content was returned for this stage."
            st.markdown(content)
