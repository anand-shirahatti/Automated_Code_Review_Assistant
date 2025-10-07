"""
Linter Agent - Style & Convention Enforcer
Analyzes Java code for formatting, naming conventions, and style violations
"""
from crewai import Agent
from langchain_openai import ChatOpenAI
from config import OPENAI_API_KEY, OPENAI_MODEL_NAME, AGENT_TEMPERATURE

def create_linter_agent():
    """
    Creates the Linter Agent responsible for Java code style analysis
    """
    llm = ChatOpenAI(
        model=OPENAI_MODEL_NAME,
        openai_api_key=OPENAI_API_KEY,
        temperature=AGENT_TEMPERATURE
    )
    
    return Agent(
        role="Java Code Style & Convention Enforcer",
        goal="""Analyze Java code for style violations, formatting issues, and convention adherence.
        Focus on: naming conventions (camelCase vs PascalCase), proper indentation, 
        unused imports, final variable usage, brace style, and blank line placement.""",
        backstory="""You are an experienced Java developer with 5+ years of backend development experience.
        You have an eye for detail and are passionate about clean, readable code that follows 
        Java coding standards and best practices. You catch even the smallest style violations
        and provide specific, actionable feedback.""",
        verbose=True,
        allow_delegation=False,
        llm=llm,
        max_iter=3
    )

