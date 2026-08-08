from dotenv import load_dotenv
import os

from langchain.agents import create_agent
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from src.tools.tools import web_search, scrape_url

# -------------------------------------------------------
# Load Environment Variables
# -------------------------------------------------------

load_dotenv()

# -------------------------------------------------------
# Initialize LLM
# -------------------------------------------------------

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0,
)

# =======================================================
# Search Agent
# =======================================================

def build_search_agent():
    """
    Agent responsible for searching the web.
    """
    return create_agent(
        model=llm,
        tools=[web_search],
        system_prompt=(
            "You are a web research specialist. "
            "Search the internet and return only relevant, reliable information."
        ),
    )

# =======================================================
# Reader Agent
# =======================================================

def build_reader_agent():
    """
    Agent responsible for reading and scraping webpages.
    """
    return create_agent(
        model=llm,
        tools=[scrape_url],
        system_prompt=(
            "You are an expert webpage reader. "
            "Extract clean, useful information from webpages."
        ),
    )

# =======================================================
# Writer Chain
# =======================================================

writer_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are an expert research writer. Write clear, structured, factual, and professional reports.",
        ),
        (
            "human",
            """
Write a detailed research report.

Topic:
{topic}

Research Collected:
{research}

Generate a professional report with the following structure:

# Introduction

# Key Findings
- At least 3 detailed findings.

# Conclusion

# Sources
List every URL found in the research.

Keep the report detailed, factual, and well-organized.
""",
        ),
    ]
)

writer_chain = writer_prompt | llm | StrOutputParser()

# =======================================================
# Critic Chain
# =======================================================

critic_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are a strict research reviewer. Critique reports honestly and provide constructive feedback.",
        ),
        (
            "human",
            """
Review the following research report.

Report:
{report}

Respond using exactly this format.

Score: X/10

Strengths
- ...
- ...

Areas to Improve
- ...
- ...

Final Verdict
...
""",
        ),
    ]
)

critic_chain = critic_prompt | llm | StrOutputParser()