"""
Documentation Agent - Javadoc Validator
Ensures comprehensive Javadoc coverage and correctness for all public interfaces
"""
from crewai import Agent
from langchain_openai import ChatOpenAI
from config import OPENAI_API_KEY, OPENAI_MODEL_NAME, AGENT_TEMPERATURE, MIN_JAVADOC_COVERAGE

def create_documentation_agent():
    """
    Creates the Documentation Agent responsible for Javadoc analysis
    """
    llm = ChatOpenAI(
        model=OPENAI_MODEL_NAME,
        openai_api_key=OPENAI_API_KEY,
        temperature=AGENT_TEMPERATURE
    )
    
    return Agent(
        role="Java API Documentation Validator",
        goal=f"""Analyze Java code for comprehensive Javadoc coverage and quality.
        Focus on: Javadoc presence for all public classes and methods, 
        completeness of @param and @return tags, description quality,
        and API contract clarity. Target minimum {MIN_JAVADOC_COVERAGE*100}% coverage.""",
        backstory="""You are a technical writer and Java developer with expertise in API design
        and documentation. You understand the importance of clear, comprehensive documentation
        for maintainable codebases. You can identify missing documentation, poorly written
        Javadoc comments, and provide specific guidance for improving API documentation.""",
        verbose=True,
        allow_delegation=False,
        llm=llm,
        max_iter=3
    )

