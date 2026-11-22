from langchain.agents import create_agent
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from tools import web_search,scrape_url
import os
from dotenv import load_dotenv

load_dotenv()

#model setup
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)


# First agent: Search
def build_search_agent():
    return create_agent(
        model=llm,
        tools=[web_search],
        system_prompt="""
        You are a web research search agent.

        Rules:
        1. For current news, call web_search before answering.
        2. Pass the complete research topic as the query argument.
        3. Use actual titles, URLs, snippets, and publication dates
           returned by the tool.
        4. Prefer recent, verifiable information.
        5. Never invent articles, URLs, publication dates, statistics,
           or claims about events.
        6. If the search tool fails, report the failure honestly.
        7. If dates are missing, say they could not be verified.
        """
    )


# Second agent: Reader
def build_reader_agent():
    return create_agent(
        model=llm,
        tools=[scrape_url],
        system_prompt="""
        You are a research reader agent.

        Rules:
        1. Read the supplied search results carefully.
        2. Select a complete URL that actually appears in those results.
        3. Call scrape_url with the required url argument.
        4. Never invent a URL.
        5. Summarize only the content returned by the scraping tool.
        6. If scraping fails, report the error and try another supplied URL.
        """
    )


#writer chain
writer_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an expert research writer. Write clear, structured and insightful reports."),
    ("human", """Write a detailed research report on the topic below.

Topic: {topic}

Research Gathered:
{research}

Structure the report as:
- Introduction
- Key Findings (minimum 3 well-explained points)
- Conclusion
- Sources (list all URLs found in the research)

Be detailed, factual and professional."""),
])

writer_chain = writer_prompt | llm | StrOutputParser()

#critic chain -> agar research mein kuch bhi galat hai tu woko score do and then kay key finding hai aur how to improve 

critic_prompt = ChatPromptTemplate.from_messages([
     ("system", "You are a sharp and constructive research critic. Be honest and specific."),
    ("human", """Review the research report below and evaluate it strictly.

Report:
{report}

Respond in this exact format:

Score: X/10

Strengths:
- ...
- ...

Areas to Improve:
- ...
- ...

One line verdict:
..."""),
])

critic_chain = critic_prompt | llm | StrOutputParser()
