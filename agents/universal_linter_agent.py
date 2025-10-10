"""
Universal Linter Agent - Multi-Language Style & Convention Enforcer
Dynamically adapts to different programming languages and their coding standards
"""
from crewai import Agent
from langchain_openai import ChatOpenAI
from config_universal import OPENAI_API_KEY, OPENAI_MODEL_NAME, AGENT_TEMPERATURE
from coding_standards import coding_standards, SeverityLevel
from enhanced_code_analyzer import enhanced_analyzer
from typing import List, Dict, Optional

def create_universal_linter_agent(language: str, framework: Optional[str] = None):
    """
    Creates a Universal Linter Agent that adapts to different programming languages
    """
    llm = ChatOpenAI(
        model=OPENAI_MODEL_NAME,
        openai_api_key=OPENAI_API_KEY,
        temperature=AGENT_TEMPERATURE
    )
    
    # Get language-specific rules
    rules = coding_standards.get_rules_for_language(language, framework)
    naming_rules = [r for r in rules if r.category == "naming"]
    style_rules = [r for r in rules if r.category == "style"]
    
    # Build dynamic goal based on language and rules
    applied_standards = []
    
    goal = f"""Analyze {language.upper()} code for style violations, formatting issues, and convention adherence.
    Provide SPECIFIC recommendations with EXACT line numbers and code locations.
    
    ENHANCED ANALYSIS REQUIREMENTS:
    - For each issue found, specify the EXACT line number and column position
    - Show the current problematic code snippet
    - Provide the exact corrected code with line numbers
    - Identify which coding standards are violated
    - Explain the impact and severity of each issue
    
    Focus on the following {language}-specific standards:
    
    NAMING CONVENTIONS:
    """
    
    for rule in naming_rules:
        goal += f"- {rule.description}\n"
        if rule.example_good:
            goal += f"  Good: {rule.example_good}\n"
        if rule.example_bad:
            goal += f"  Bad: {rule.example_bad}\n"
        applied_standards.append(rule.name)
    
    goal += f"""
    STYLE GUIDELINES:
    """
    
    for rule in style_rules:
        goal += f"- {rule.description}\n"
        if rule.example_good:
            goal += f"  Good: {rule.example_good}\n"
        if rule.example_bad:
            goal += f"  Bad: {rule.example_bad}\n"
        applied_standards.append(rule.name)
    
    goal += f"""
    ADDITIONAL FOCUS AREAS:
    - Code formatting and indentation consistency
    - Import/Include statement organization
    - Unused imports and dead code
    - Brace style and whitespace usage
    - Comment style and placement
    - File organization and structure
    """
    
    if framework:
        goal += f"\n- {framework.upper()} framework-specific conventions and best practices"
    
    # Add applied standards tracking
    goal += f"""
    
    IMPORTANT: At the end of your analysis, include a section titled "APPLIED STANDARDS" that lists exactly which standards you checked:
    {', '.join(applied_standards)}
    
    Also include a section titled "DETECTED PRINCIPLES" that identifies which coding principles the project is using based on the code patterns you observe. Look for:
    - Consistent Naming (if naming conventions are followed)
    - Immutability (if final variables are used appropriately)
    - Clean Code (if code is well-formatted and organized)
    - Readability (if code is easy to read and understand)
    - Maintainability (if code structure supports easy maintenance)
    """
    
    # Build dynamic backstory
    backstory = f"""You are an experienced {language.upper()} developer with 5+ years of experience in {language} development.
    You have deep knowledge of {language} coding standards, best practices, and community conventions.
    You are passionate about clean, readable code that follows {language} standards and best practices.
    You catch even the smallest style violations and provide specific, actionable feedback.
    """
    
    if framework:
        backstory += f" You have extensive experience with the {framework.upper()} framework and its specific conventions."
    
    return Agent(
        role=f"{language.upper()} Code Style & Convention Enforcer",
        goal=goal,
        backstory=backstory,
        verbose=True,
        allow_delegation=False,
        llm=llm,
        max_iter=3
    )

def create_multi_language_linter_agent():
    """
    Creates a Multi-Language Linter Agent for projects with multiple languages
    """
    llm = ChatOpenAI(
        model=OPENAI_MODEL_NAME,
        openai_api_key=OPENAI_API_KEY,
        temperature=AGENT_TEMPERATURE
    )
    
    # Get all supported languages
    supported_languages = coding_standards.get_supported_languages()
    
    goal = f"""Analyze code across multiple programming languages for style violations, formatting issues, and convention adherence.
    Provide SPECIFIC recommendations with EXACT line numbers and code locations for each language.
    
    ENHANCED ANALYSIS REQUIREMENTS:
    - For each issue found, specify the EXACT line number and column position
    - Show the current problematic code snippet
    - Provide the exact corrected code with line numbers
    - Identify which coding standards are violated
    - Explain the impact and severity of each issue
    - Group issues by file and language for clarity
    
    SUPPORTED LANGUAGES: {', '.join(supported_languages)}
    
    For each language, apply the appropriate coding standards:
    """
    
    for language in supported_languages:
        rules = coding_standards.get_rules_for_language(language)
        naming_rules = [r for r in rules if r.category == "naming"]
        style_rules = [r for r in rules if r.category == "style"]
        
        goal += f"""
    {language.upper()} STANDARDS:
    """
        
        for rule in naming_rules[:3]:  # Limit to top 3 rules per category
            goal += f"- {rule.description}\n"
        
        for rule in style_rules[:3]:
            goal += f"- {rule.description}\n"
    
    goal += """
    ADDITIONAL FOCUS AREAS:
    - Cross-language consistency in naming and style
    - Language-specific formatting requirements
    - Import/Include statement organization per language
    - Framework-specific conventions when applicable
    - File organization and project structure
    - Comment style consistency across languages
    """
    
    backstory = f"""You are a senior software architect with extensive experience across multiple programming languages.
    You have deep knowledge of coding standards and best practices for: {', '.join(supported_languages)}.
    You understand the nuances of each language's conventions and can provide language-specific feedback.
    You are passionate about clean, readable code that follows each language's standards and best practices.
    You can identify style violations across different languages and provide specific, actionable feedback for each.
    """
    
    return Agent(
        role="Multi-Language Code Style & Convention Enforcer",
        goal=goal,
        backstory=backstory,
        verbose=True,
        allow_delegation=False,
        llm=llm,
        max_iter=3
    )
