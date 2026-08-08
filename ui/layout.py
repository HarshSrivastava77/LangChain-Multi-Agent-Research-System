import streamlit as st

from ui.helpers import safe_text


AGENTS = (
    {
        "number": "01",
        "name": "Scout",
        "role": "Search agent",
        "description": "Finds recent, reliable sources across the web.",
        "icon": "⌕",
        "accent": "cyan",
    },
    {
        "number": "02",
        "name": "Sift",
        "role": "Reader agent",
        "description": "Selects relevant pages and extracts detailed context.",
        "icon": "◫",
        "accent": "violet",
    },
    {
        "number": "03",
        "name": "Quill",
        "role": "Writer chain",
        "description": "Turns the evidence into a clear, structured report.",
        "icon": "✎",
        "accent": "amber",
    },
    {
        "number": "04",
        "name": "Lens",
        "role": "Critic chain",
        "description": "Reviews the final report for quality and completeness.",
        "icon": "◇",
        "accent": "rose",
    },
)


def render_hero():
    st.markdown(
        """
        <header class="hero" aria-labelledby="page-title">
            <div class="hero__eyebrow"><span></span> Multi-agent intelligence</div>
            <h1 id="page-title">Research at the speed<br>of <em>curiosity.</em></h1>
            <p class="hero__copy">
                One question. Four specialized AI collaborators. A source-backed,
                structured report—researched and reviewed in a single workflow.
            </p>
            <div class="hero__meta" aria-label="Product capabilities">
                <span>Live web research</span>
                <span>Deep content extraction</span>
                <span>Quality review</span>
            </div>
        </header>
        """,
        unsafe_allow_html=True,
    )


def render_agent_roster():
    cards = "".join(
        f"""
        <article class="agent-card agent-card--{agent['accent']}">
            <div class="agent-card__top">
                <span class="agent-avatar" aria-hidden="true">{agent['icon']}</span>
                <span class="agent-card__number">{agent['number']}</span>
            </div>
            <div class="agent-card__role">{agent['role']}</div>
            <h3>{agent['name']}</h3>
            <p>{agent['description']}</p>
        </article>
        """
        for agent in AGENTS
    )

    st.markdown(
        f"""
        <section class="agents" aria-labelledby="agents-title">
            <div class="section-heading">
                <div>
                    <span class="section-kicker">Your research team</span>
                    <h2 id="agents-title">Specialists at every step</h2>
                </div>
                <p>Each collaborator owns a distinct stage of the pipeline.</p>
            </div>
            <div class="agent-grid">{cards}</div>
        </section>
        """,
        unsafe_allow_html=True,
    )


def render_research_form():
    st.markdown(
        """
        <section class="prompt-heading" aria-labelledby="prompt-title">
            <span class="section-kicker">Start a new inquiry</span>
            <h2 id="prompt-title">What would you like to understand?</h2>
            <p>Be specific for a more focused and useful report.</p>
        </section>
        """,
        unsafe_allow_html=True,
    )

    with st.form("research_form", clear_on_submit=False):
        topic = st.text_area(
            "Research topic",
            key="topic_input",
            placeholder="e.g. How is generative AI changing healthcare in India?",
            help="Describe the subject, region, timeframe, or perspective you care about.",
            height=112,
            label_visibility="collapsed",
        )
        left, right = st.columns([3, 1])
        with left:
            st.caption("↵ The full workflow may take a few minutes to complete.")
        with right:
            submitted = st.form_submit_button(
                "Begin research  →",
                use_container_width=True,
                type="primary",
            )

    return topic, submitted


def render_agent_activity(container, state):
    if state == "working":
        title = "Your agent team is at work"
        description = "The pipeline is running all four stages in sequence."
        status_class = "is-working"
        status_label = "In progress"
    elif state == "complete":
        title = "Research complete"
        description = "All four collaborators completed their assignments."
        status_class = "is-complete"
        status_label = "Complete"
    else:
        title = "Pipeline interrupted"
        description = "The team could not finish this research run."
        status_class = "is-error"
        status_label = "Needs attention"

    steps = "".join(
        f"""
        <div class="activity-agent activity-agent--{agent['accent']}">
            <span class="activity-agent__avatar">{agent['icon']}</span>
            <span><strong>{agent['name']}</strong><small>{agent['role']}</small></span>
        </div>
        """
        for agent in AGENTS
    )

    container.markdown(
        f"""
        <section class="activity {status_class}" role="status" aria-live="polite">
            <div class="activity__header">
                <div><h3>{title}</h3><p>{description}</p></div>
                <span class="status-pill"><i></i>{status_label}</span>
            </div>
            <div class="activity__track">{steps}</div>
        </section>
        """,
        unsafe_allow_html=True,
    )


def render_results_header(topic):
    st.markdown(
        f"""
        <section class="results-heading" aria-labelledby="results-title">
            <div>
                <span class="section-kicker">Completed research</span>
                <h2 id="results-title">Your research workspace</h2>
            </div>
            <div class="topic-chip" title="Research topic">{safe_text(topic)}</div>
        </section>
        """,
        unsafe_allow_html=True,
    )


def render_empty_state():
    st.markdown(
        """
        <section class="empty-state" aria-label="No research report yet">
            <div class="empty-state__icon">✦</div>
            <h3>Your report will appear here</h3>
            <p>Start with a topic above. The team will return search findings,
            extracted context, a final report, and an independent critique.</p>
        </section>
        """,
        unsafe_allow_html=True,
    )
