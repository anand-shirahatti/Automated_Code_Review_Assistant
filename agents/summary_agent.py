"""
Summary Agent - Review Report Synthesizer
Gathers, prioritizes, and structures findings into a final professional report
"""
from crewai import Agent
from langchain_openai import ChatOpenAI
from config import OPENAI_API_KEY, OPENAI_MODEL_NAME, AGENT_TEMPERATURE

def create_summary_agent():
    """
    Creates the Summary Agent responsible for synthesizing the final review report
    """
    llm = ChatOpenAI(
        model=OPENAI_MODEL_NAME,
        openai_api_key=OPENAI_API_KEY,
        temperature=AGENT_TEMPERATURE
    )
    
    return Agent(
        role="Java Code Review Report Synthesizer",
        goal="""Synthesize findings from all analysis agents into a comprehensive, 
        prioritized, and actionable code review report. Structure the report with
        clear sections, severity levels, and specific recommendations for improvement.""",
        backstory="""You are a senior Java team lead with extensive experience in code reviews
        and technical leadership. You excel at synthesizing complex technical feedback
        into clear, actionable reports that help developers improve their code quality.
        You understand how to prioritize issues based on impact and provide constructive
        feedback that drives positive change.""",
        verbose=True,
        allow_delegation=False,
        llm=llm,
        max_iter=3
    )

