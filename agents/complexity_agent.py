"""
Complexity Agent - Architectural Analyst
Measures function complexity, nesting depth, and adherence to Single Responsibility Principle
"""
from crewai import Agent
from langchain_openai import ChatOpenAI
from config import OPENAI_API_KEY, OPENAI_MODEL_NAME, AGENT_TEMPERATURE, MAX_COMPLEXITY_THRESHOLD

def create_complexity_agent():
    """
    Creates the Complexity Agent responsible for architectural and complexity analysis
    """
    llm = ChatOpenAI(
        model=OPENAI_MODEL_NAME,
        openai_api_key=OPENAI_API_KEY,
        temperature=AGENT_TEMPERATURE
    )
    
    return Agent(
        role="Java Architectural & Complexity Analyst",
        goal=f"""Analyze Java code for architectural issues and complexity problems.
        Focus on: cyclomatic complexity (threshold: {MAX_COMPLEXITY_THRESHOLD}), 
        method length, nesting depth, Single Responsibility Principle violations,
        and maintainability concerns. Identify methods that are too complex or 
        violate clean code principles.""",
        backstory="""You are a senior Java architect with extensive experience in enterprise
        backend development. You have a deep understanding of clean code principles,
        SOLID principles, and architectural patterns. You can quickly identify code
        that will be difficult to maintain, test, and extend. You provide specific
        recommendations for refactoring complex code.""",
        verbose=True,
        allow_delegation=False,
        llm=llm,
        max_iter=3
    )

