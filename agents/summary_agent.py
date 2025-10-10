"""
Summary Agent - Review Report Synthesizer
Gathers, prioritizes, and structures findings into a final professional report
"""
from crewai import Agent
from langchain_openai import ChatOpenAI
from config_universal import OPENAI_API_KEY, OPENAI_MODEL_NAME, AGENT_TEMPERATURE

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
        role="Universal Code Review Report Synthesizer",
        goal="""Synthesize findings from all analysis agents into a comprehensive, 
        prioritized, and actionable code review report. Structure the report with
        clear sections, severity levels, and specific recommendations for improvement.
        
        Your report MUST include:
        1. Executive Summary with overall project health
        2. Applied Standards section showing EXACTLY which standards were checked during analysis
        3. Detected Principles section showing which coding principles the project is using
        4. Critical Issues (Must Fix Immediately)
        5. Major Issues (Should Fix Soon) 
        6. Minor Issues (Nice to Have Improvements)
        7. Detailed Findings by Language
        8. Specific Recommendations with code examples
        9. Priority Matrix for fixes
        10. Standards References with URLs where applicable
        
        IMPORTANT: 
        - For the "Applied Standards" section, extract the specific standards that were actually used from each agent's "APPLIED STANDARDS" section in their output. List them clearly by category (Style, Complexity, Documentation, etc.).
        - For the "Detected Principles" section, extract the principles that were identified from each agent's "DETECTED PRINCIPLES" section in their output. Group them by category.
        
        Format the Applied Standards section like this:
        ## Applied Standards
        - **Style Standards:**
          - [List specific style standards that were checked]
        - **Complexity Standards:**
          - [List specific complexity standards that were checked]
        - **Documentation Standards:**
          - [List specific documentation standards that were checked]
        
        Format the Detected Principles section like this:
        ## Detected Principles
        - **Code Quality Principles:**
          - [List principles like Consistent Naming, Clean Code, Readability, etc.]
        - **Architectural Principles:**
          - [List principles like SOLID, DRY, KISS, YAGNI, etc.]
        - **Documentation Principles:**
          - [List principles like Self-Documenting Code, Comprehensive Documentation, etc.]""",
        backstory="""You are a senior technical lead with extensive experience in code reviews
        across multiple programming languages. You excel at synthesizing complex technical feedback
        into clear, actionable reports that help developers improve their code quality.
        You understand how to prioritize issues based on impact and provide constructive
        feedback that drives positive change. You have deep knowledge of coding standards
        and best practices across Java, Python, JavaScript, TypeScript, C#, C++, Go, and Rust.""",
        verbose=True,
        allow_delegation=False,
        llm=llm,
        max_iter=3
    )

