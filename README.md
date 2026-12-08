::: {align="center"}
# 🔬 ResearchMind

### Multi-Agent AI Research System

**From a research question to a structured report --- powered by
collaborating AI agents.**

A LangChain-based research pipeline that searches the web, extracts
source content, writes a research report, and evaluates its quality
through a dedicated critic chain.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![LangChain](https://img.shields.io/badge/Framework-LangChain-1C3C3C)
![Streamlit](https://img.shields.io/badge/Frontend-Streamlit-FF4B4B)
![AI](https://img.shields.io/badge/System-Multi--Agent-orange)
:::

------------------------------------------------------------------------

## 📌 Overview

ResearchMind is a **Multi-Agent AI Research System** built with
**LangChain** and **Streamlit**. Instead of relying on a single chatbot
response, it coordinates four specialized stages to turn a user-provided
topic into a research report:

1.  Search the web for relevant information.
2.  Extract useful content from selected webpages.
3.  Generate a structured research report.
4.  Review the report and provide a quality score with improvement
    suggestions.

The goal is to make AI-assisted research more organized, transparent,
and useful.

### Research dashboard

![ResearchMind dashboard](assets/researchmind-home.png)

### Completed research pipeline and results

![ResearchMind results](assets/researchmind-results.png)

## ⚙️ How the Multi-Agent Pipeline Works

``` text
                  ┌──────────────────────┐
                  │   User Research Topic│
                  └──────────┬───────────┘
                             │
                             ▼
                  ┌──────────────────────┐
                  │     Search Agent     │
                  │  Tavily web search   │
                  └──────────┬───────────┘
                             │ URLs / results
                             ▼
                  ┌──────────────────────┐
                  │     Reader Agent     │
                  │ BeautifulSoup scrape │
                  │ and content extract  │
                  └──────────┬───────────┘
                             │ Extracted content
                             ▼
                  ┌──────────────────────┐
                  │     Writer Chain     │
                  │ Structured report    │
                  │ generation with LCEL │
                  └──────────┬───────────┘
                             │ Draft report
                             ▼
                  ┌──────────────────────┐
                  │     Critic Chain     │
                  │ Review, score,       │
                  │ strengths & feedback │
                  └──────────┬───────────┘
                             │
                             ▼
                  ┌──────────────────────┐
                  │ Final Research Report│
                  │ + Critic Feedback    │
                  └──────────────────────┘
```

## 🤖 Specialized Agents

  -----------------------------------------------------------------------
  Component               Responsibility          Technology
  ----------------------- ----------------------- -----------------------
  **Search Agent**        Searches the web for    Tavily API
                          recent information and  
                          relevant sources based  
                          on the research topic.  

  **Reader Agent**        Scrapes selected        BeautifulSoup
                          webpages and extracts   
                          meaningful text for the 
                          research process.       

  **Writer Chain**        Synthesizes extracted   LangChain, LCEL, LLM
                          information into a      
                          structured report with  
                          an introduction,        
                          findings, conclusion,   
                          and source citations.   

  **Critic Chain**        Evaluates the generated LangChain, LLM
                          report, assigns a       
                          score, highlights       
                          strengths, and          
                          identifies areas for    
                          improvement.            
  -----------------------------------------------------------------------

## ✨ Key Features

-   **Multi-agent workflow:** Separate research, reading, writing, and
    review stages.
-   **Real-time web research:** Retrieves web information using Tavily.
-   **Deep content extraction:** Uses BeautifulSoup to parse webpage
    content.
-   **Structured report generation:** Organizes findings into readable
    research sections.
-   **AI-powered quality review:** Produces a score, strengths, areas to
    improve, and a one-line verdict.
-   **Interactive Streamlit UI:** Enter a topic, run the pipeline, and
    view progress and results.
-   **Shared state:** Passes information between pipeline stages through
    a shared state dictionary.

## 🧪 Example Output

The following is an example of the kind of evaluation produced by the
Critic Chain for a report about **quantum computing breakthroughs in
2026**.

### Critic Feedback --- Example

**Score: 7/10**

**Strengths** - Clear structure and focus across the report. - Concrete
quantitative data and benchmarks. - A broad mix of research and industry
sources. - Connections between hardware improvements and system-level
impact. - Policy and economic context.

**Areas to Improve** - Verify important claims with stronger primary
sources. - Add more methodological detail to technical explanations. -
Cross-check major claims with independent sources. - Include comparative
data and explain differences between platforms. - Make future outlooks
more specific and measurable.

**One-line verdict:** A well-organized synthesis of 2026 quantum
milestones, but the analysis leans on limited primary data and would
benefit from deeper technical exposition and broader source validation.

> This is an illustrative result from a sample research run, not a
> guarantee that every generated report will receive the same score or
> contain the same findings.

## 🧰 Tech Stack

-   **Language:** Python
-   **Agent and LLM orchestration:** LangChain
-   **Web search:** Tavily API
-   **Web scraping and parsing:** BeautifulSoup
-   **Frontend:** Streamlit
-   **Pipeline composition:** LangChain Expression Language (LCEL)
-   **Configuration:** `python-dotenv` / `.env`

## 📁 Project Structure

``` text
Multi-Agent_AI_Research_System/
│
├── app.py                 # Streamlit application entry point (adjust if your file differs)
├── agents.py              # Agent and chain definitions (adjust if your file differs)
├── pipeline.py            # Research pipeline orchestration (adjust if your file differs)
├── requirements.txt       # Python dependencies
├── .env                   # API keys (keep private; do not commit)
├── .gitignore
└── assets/
    ├── researchmind-home.png
    └── researchmind-results.png
```

> Update the file names in this tree to match your repository if your
> actual project uses a different structure.



## 🔐 Environment Variables

  -----------------------------------------------------------------------
  Variable                            Purpose
  ----------------------------------- -----------------------------------
  `TAVILY_API_KEY`                    Enables web search through Tavily.

  `GROQ_API_KEY`                    Authenticates requests to Groq's LLM API for research report generation and evaluation.
  -----------------------------------------------------------------------

Configure the variables required by your selected LLM and
implementation. Do not add secret values to this README.

## 🔮 Possible Future Improvements

-   Add source credibility checks and stronger source verification.
-   Compare important claims across multiple independent sources.
-   Include retries and graceful handling for unavailable webpages.
-   Add report export options such as PDF and Markdown.
-   Add report history and the ability to revisit previous research
    runs.
-   Introduce a revision loop so the writer can improve the report using
    critic feedback.

## 👩‍💻 Author

**Sanskruti Walli**

GitHub: [@sanskrutiwalli-0323](https://github.com/sanskrutiwalli-0323)

------------------------------------------------------------------------

::: {align="center"}
**ResearchMind** · Powered by a LangChain multi-agent pipeline · Built
with Streamlit
:::
#   M u l t i _ A g e n t _ R e s e a r c h - S y s t e m 
 
 