# 🧭 Atlas — LangChain Multi-Agent Research System

<p align="center">
  <strong>Turn one research question into a searched, extracted, written, and reviewed report.</strong>
</p>

<p align="center">
  🔬 Research Automation • 🤖 Multi-Agent Orchestration • 📝 Intelligent Report Generation
</p>

<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white">
  <img alt="LangChain" src="https://img.shields.io/badge/LangChain-Agents%20%2B%20Chains-1C3C3C">
  <img alt="Groq" src="https://img.shields.io/badge/Groq-llama--3.3--70b--versatile-F55036">
  <img alt="Tavily" src="https://img.shields.io/badge/Search-Tavily-4A6CF7">
  <img alt="Streamlit" src="https://img.shields.io/badge/UI-Streamlit-FF4B4B?logo=streamlit&logoColor=white">
  <img alt="License" src="https://img.shields.io/badge/License-MIT-green">
</p>

![Atlas Multi-Agent Research workspace](assets/atlas-preview.svg)

Atlas is a LangChain-powered research application with a polished Streamlit
workspace. Four specialized components collaborate in sequence: **two autonomous
agents** gather evidence from the live web, and **two processing chains** turn
that evidence into a structured report and an independent quality review.

---

## 📑 Table of Contents

- [Features](#-features)
- [Architecture](#️-architecture)
- [Why 2 Agents + 2 Chains](#-why-2-agents--2-chains)
- [Technologies Used](#️-technologies-used)
- [Project Structure](#-project-structure)
- [Prerequisites](#-prerequisites)
- [Installation](#-installation)
- [Usage](#-usage)
- [Workflow](#-workflow)
- [Environment Variables](#-environment-variables)
- [Output Contract](#-output-contract)
- [Example Output](#-example-output)
- [Troubleshooting](#-troubleshooting)
- [Privacy, Cost, and Limits](#-privacy-cost-and-limits)
- [Validation](#-validation)
- [Roadmap](#-roadmap)
- [Contributing](#-contributing)
- [License](#-license)
- [Acknowledgments](#-acknowledgments)

---

## 🌟 Features

- **Multi-agent architecture** — specialized components for searching, reading, writing, and critiquing
- **Four-stage workflow** — search → read → write → review
- **Automated web research** through the Tavily API
- **Smart content extraction** with multiple fallback strategies (Trafilatura → Readability → BeautifulSoup)
- **AI-powered report generation** using Llama 3.3 70B through Groq
- **Independent quality evaluation** with a 1–10 score, strengths, and improvements
- **Explicit workflow state** persisted between every stage
- **Interactive Streamlit UI** — responsive across desktop, tablet, and mobile
- **Light and dark modes** with a persistent session preference
- **Every intermediate result exposed** in four focused tabs, not just the final report
- **Pipeline orchestration** with clear feedback and user-friendly error handling

---

## 🏗️ Architecture

![Workflow showing two agents and two chains](assets/agent-workflow.svg)

The research topic enters at the top. Each agent calls an external tool, writes
its result into workflow state, and hands richer context to the next stage. The
writer and critic chains both read the accumulated state and converge on the
final output.

```mermaid
graph TD
    A["You give a research topic"] --> B["First agent — Search Agent<br/>AgentExecutor + web_search_tool"]
    B <-->|"Fetching real-time data"| T1["Tool 1 — Tavily API<br/>live web results"]
    B --> S1["state['search_results'] saved"]
    S1 --> C["Second agent — Reader Agent<br/>AgentExecutor + scrape_url_tool"]
    C <-->|"Fetching more information"| T2["Tool 2 — BeautifulSoup<br/>scrapes pages"]
    C --> S2["state['scraped_content'] saved"]
    S2 --> D["Writer chain"]
    S2 --> E["Critic chain"]
    D --> F["Final output"]
    E --> F

    classDef io fill:#a8e6a3,stroke:#4b7a48,color:#12300f;
    classDef agent fill:#c9b6f2,stroke:#6a4fbb,color:#1e1236;
    classDef tool fill:#f4a6a6,stroke:#c25c5c,color:#3a1010;
    classDef state fill:#fbd3b4,stroke:#d2895a,color:#3a2210;
    classDef chain fill:#c6c6c6,stroke:#7d7d7d,color:#1f1f1f;

    class A,F io;
    class B,C agent;
    class T1,T2 tool;
    class S1,S2 state;
    class D,E chain;
```

**Legend**

| Color | Meaning | Nodes |
|---|---|---|
| 🟩 Green | Input / output | Research topic, final output |
| 🟪 Purple | Autonomous agent | Search Agent, Reader Agent |
| 🟥 Red | External tool | Tavily API, BeautifulSoup scraper |
| 🟧 Orange | Workflow state | `search_results`, `scraped_content` |
| ⬜ Grey | Processing chain | Writer chain, Critic chain |

### Application layers

```text
┌─────────────────────────────────────────────────────┐
│              Streamlit UI (app.py)                  │
│        Multi-Agent Research Assistant Interface     │
└──────────────────────┬──────────────────────────────┘
                       │
┌──────────────────────▼──────────────────────────────┐
│         Research Pipeline (pipeline.py)             │
│       Orchestrates the four-stage workflow          │
└──────────────────────┬──────────────────────────────┘
                       │
   ┌───────────────────┼───────────────────┬─────────────────┐
   │                   │                   │                 │
┌──▼────────┐   ┌──────▼──────┐   ┌────────▼──────┐  ┌───────▼──────┐
│  Scout    │   │    Sift     │   │     Quill     │  │     Lens     │
│  Search   │   │   Reader    │   │    Writer     │  │    Critic    │
│  agent    │   │   agent     │   │    chain      │  │    chain     │
└──┬────────┘   └──────┬──────┘   └───────────────┘  └──────────────┘
   │                   │
   │  ┌────────────────▼─────────────────┐
   └─▶│          Tools layer             │
      │   • web_search_tool  (Tavily)    │
      │   • scrape_url_tool  (BS4 etc.)  │
      └──────────────────────────────────┘
```

### Stage reference

| Stage | UI identity | Implementation | Tool | Writes to state | Responsibility |
|---|---|---|---|---|---|
| 1 | **Scout** | `AgentExecutor` | `web_search_tool` → Tavily API | `search_results` | Discovers recent and relevant web sources |
| 2 | **Sift** | `AgentExecutor` | `scrape_url_tool` → BeautifulSoup | `scraped_content` | Selects a URL and extracts clean, readable content |
| 3 | **Quill** | LangChain prompt chain | — | `report` | Composes a structured, professional research report |
| 4 | **Lens** | LangChain prompt chain | — | `feedback` | Scores the report and suggests improvements |

---

## 🧠 Why 2 Agents + 2 Chains

The split is deliberate, and it is the core design idea of the project.

**Agents (Scout and Sift)** are wrapped in an `AgentExecutor`. They reason about
which tool to call and with what arguments, then act on the outside world —
querying Tavily, picking a promising URL, fetching and parsing the page. Their
behaviour is non-deterministic because the web is non-deterministic.

**Chains (Quill and Lens)** are fixed prompt pipelines with no tool access. They
receive text and return text. Because they cannot reach outside the process, they
are cheaper, faster, and far easier to reason about — exactly what you want for
synthesis and evaluation.

Keeping Lens on a separate chain from Quill matters: the critic never sees the
writer's internal reasoning, only the finished report, so the review stays
independent rather than self-congratulatory.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| **LangChain** | Multi-agent orchestration and chain management |
| **Groq — `llama-3.3-70b-versatile`** | Default language model for agents and chains |
| **OpenAI — `gpt-4o-mini`** | Optional alternative provider (`langchain-openai` is installed) |
| **Streamlit** | Interactive web UI |
| **Tavily API** | Web search and information retrieval |
| **BeautifulSoup4** | HTML parsing and content extraction |
| **Trafilatura** | Primary article extraction strategy |
| **Readability-lxml** | Fallback article extraction |
| **python-dotenv** | Environment configuration management |
| **Rich** | Terminal output formatting |

> **Provider note:** `requirements.txt` ships both `langchain-groq` and
> `langchain-openai`. Atlas runs on Groq by default; switching to OpenAI means
> changing the model client in `src/agents/agents.py` and supplying
> `OPENAI_API_KEY` instead of `GROQ_API_KEY`.

---

## 📁 Project Structure

```text
Day06)MultiAgent/
├── .streamlit/
│   └── config.toml          # Streamlit shell theme and server settings
├── assets/
│   ├── agent-workflow.svg   # Agent and chain data-flow diagram
│   ├── atlas-preview.svg    # README preview artwork
│   └── style.css            # Responsive light/dark visual system
├── src/
│   ├── __init__.py
│   ├── agents/
│   │   ├── __init__.py
│   │   └── agents.py        # Search/reader agents and writer/critic chains
│   ├── pipelines/
│   │   ├── __init__.py
│   │   └── pipeline.py      # Four-stage orchestration
│   └── tools/
│       ├── __init__.py
│       └── tools.py         # Tavily search and URL extraction tools
├── ui/
│   ├── cards.py             # Shared presentation components
│   ├── helpers.py           # Session state and CSS loading
│   ├── layout.py            # Hero, agent roster, form, and activity UI
│   ├── report.py            # Result tabs
│   └── sidebar.py           # Theme, examples, and workspace controls
├── .env.example             # Environment variable template
├── app.py                   # Streamlit application entry point
├── main.py                  # Command-line pipeline example
├── requirements.txt         # Python dependencies
├── LICENSE                  # MIT license
└── README.md
```

---

## 📋 Prerequisites

- Python 3.10 or newer (3.11 recommended)
- A [Groq API key](https://console.groq.com/keys)
- A [Tavily API key](https://app.tavily.com/home)
- Internet access for model calls, search, and webpage extraction

---

## 🚀 Installation

### 1. Get the project

```bash
git clone https://github.com/yourusername/LangChain-Multi-Agent-Research-System.git
cd LangChain-Multi-Agent-Research-System
```

Working from a local folder instead? PowerShell paths containing spaces or
parentheses must be quoted:

```powershell
Set-Location "C:\Users\sriva\Agentic Ai\Day06)MultiAgent"
```

### 2. Create an environment

**venv**

```bash
python -m venv .venv
source .venv/bin/activate          # macOS / Linux
.\.venv\Scripts\Activate.ps1       # Windows PowerShell
```

**Conda**

```bash
conda create -n langagent python=3.11 -y
conda activate langagent
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API keys

Copy `.env.example` to `.env`:

```bash
cp .env.example .env               # macOS / Linux
Copy-Item .env.example .env        # Windows PowerShell
```

Add your credentials:

```dotenv
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
# OPENAI_API_KEY=your_openai_api_key   # only if you switch providers
```

> ⚠️ **Never** commit `.env` or expose API keys in frontend code, screenshots,
> issues, or chat messages. The repository's `.gitignore` excludes `.env`.

---

## 💡 Usage

### Streamlit UI (recommended)

```bash
streamlit run app.py
# or, if the streamlit binary isn't on PATH:
python -m streamlit run app.py
```

Open [http://localhost:8501](http://localhost:8501) if the browser does not open
automatically. Stop the server with `Ctrl+C`.

### Command line

```bash
python main.py
```

Edit the `topic` variable in `main.py` to research a different question.

### In the app

1. Enter a focused research question, or choose an example from the sidebar.
2. Select **Begin research**.
3. Wait while the four pipeline stages execute sequentially.
4. Review the completed workspace:
   - **Search findings** — initial research returned by Scout
   - **Source notes** — extracted page context returned by Sift
   - **Final report** — structured synthesis written by Quill
   - **Quality review** — score and critique produced by Lens
5. Select **New research** in the sidebar to clear the current workspace.

For stronger results, include the subject, geographic scope, timeframe, and the
specific question you want answered.

**Weak prompt:** `AI regulation`
**Strong prompt:** `What changed in EU AI Act enforcement obligations for general-purpose model providers between 2025 and 2026?`

---

## 🔄 Workflow

1. **User input** — a research topic arrives from the UI or `main.py`
2. **Search phase** — Scout queries the web through Tavily and saves `search_results`
3. **Reading phase** — Sift picks a promising URL, extracts it, and saves `scraped_content`
4. **Writing phase** — Quill synthesizes the findings into a structured report
5. **Review phase** — Lens evaluates the report and returns a score with critique
6. **Output** — the workspace renders all four artifacts side by side

---

## 🔑 Environment Variables

| Variable | Required | Purpose |
|---|:---:|---|
| `GROQ_API_KEY` | Yes | Authenticates Llama model requests through Groq |
| `TAVILY_API_KEY` | Yes | Authenticates live web searches through Tavily |
| `OPENAI_API_KEY` | Optional | Only needed if you switch the model client to OpenAI |

Changing `.env` requires a complete Streamlit restart, because the clients are
initialized when the Python modules are imported.

---

## 📦 Output Contract

The pipeline returns one dictionary. The Streamlit interface preserves this
contract and maps each field to a result tab:

```python
{
    "search_results": "...",   # Stage 1 — Scout
    "scraped_content": "...",  # Stage 2 — Sift
    "report": "...",           # Stage 3 — Quill
    "feedback": "...",         # Stage 4 — Lens
}
```

The pipeline is currently a blocking call. The interface displays pipeline-level
activity, but true token streaming or exact per-agent progress would require a
backend streaming/event contract.

---

## 📊 Example Output

Reports produced by Atlas typically include:

- A comprehensive introduction and background
- Key findings with detailed explanations
- Well-sourced conclusions
- Structured sections with consistent formatting
- A quality score from 1–10, plus strengths and concrete improvements from Lens

---

## 🧰 Troubleshooting

<details>
<summary><strong>Groq rate-limit error (<code>429</code>)</strong></summary>

Wait for the retry period shown by Groq, use a key from an organization with
available quota, or upgrade the Groq service tier. Multiple keys in the same
organization may share the same quota.
</details>

<details>
<summary><strong>Invalid or missing API key</strong></summary>

Confirm that `.env` is in the same directory as `app.py`, contains both required
variables, and has no quotes or extra spaces around the values. Restart Streamlit
after editing it.
</details>

<details>
<summary><strong>Terminal shows results but the browser does not</strong></summary>

Wait for the completion rerun, then refresh the browser. If needed, stop and
restart Streamlit and submit the topic again; results from a terminated process
cannot be recovered.
</details>

<details>
<summary><strong>PowerShell reports <code>Unexpected token ')'</code></strong></summary>

Quote the project path and use `Set-Location`:

```powershell
Set-Location "C:\Users\sriva\Agentic Ai\Day06)MultiAgent"
```
</details>

<details>
<summary><strong>A webpage cannot be extracted</strong></summary>

Some sites block automated requests or render content entirely with JavaScript.
The scraper tries Trafilatura, then Readability, then BeautifulSoup, but
availability ultimately depends on the source website.
</details>

---

## 🔒 Privacy, Cost, and Limits

Research questions and collected content are sent to Groq and Tavily. Their
privacy policies, pricing, quotas, and rate limits apply. Web extraction also
makes requests to third-party websites. Do not submit confidential, regulated,
or personally identifiable information unless your service agreements permit it.

---

## ✅ Validation

Useful local checks:

```powershell
python -m compileall -q app.py ui src
python -m pip check
```

---

## 🗺️ Roadmap

- [ ] Streaming/event contract so per-agent progress is real rather than simulated
- [ ] Multi-source reading instead of a single selected URL
- [ ] Optional revision loop: Lens feedback fed back into Quill
- [ ] Export the workspace to Markdown or PDF
- [ ] Caching of search and extraction results to reduce API spend

---

## 🤝 Contributing

Contributions are welcome — please open an issue first for anything substantial.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m "Add AmazingFeature"`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a pull request

---

## 📄 License

Released under the MIT License — see [LICENSE](LICENSE) for details.

---

## 🙏 Acknowledgments

- Built with [LangChain](https://langchain.com/)
- Inference by [Groq](https://groq.com/)
- Search powered by [Tavily](https://tavily.com)
- UI built with [Streamlit](https://streamlit.io/)
- Inspired by agentic AI research patterns

---

## 📧 Support

Open an issue on GitHub or contact the maintainers.

**Happy researching! 🚀**
