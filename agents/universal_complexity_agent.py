"""
Universal Complexity Agent - Multi-Language Architectural Analyst
Dynamically adapts to different programming languages and their complexity metrics
"""
from crewai import Agent
from langchain_openai import ChatOpenAI
from config_universal import OPENAI_API_KEY, OPENAI_MODEL_NAME, AGENT_TEMPERATURE
from coding_standards import coding_standards, SeverityLevel
from typing import List, Dict, Optional

def create_universal_complexity_agent(language: str, framework: Optional[str] = None):
    """
    Creates a Universal Complexity Agent that adapts to different programming languages
    """
    llm = ChatOpenAI(
        model=OPENAI_MODEL_NAME,
        openai_api_key=OPENAI_API_KEY,
        temperature=AGENT_TEMPERATURE
    )
    
    # Get language-specific complexity rules
    rules = coding_standards.get_rules_for_language(language, framework)
    performance_rules = [r for r in rules if r.category == "performance"]
    error_handling_rules = [r for r in rules if r.category == "error_handling"]
    memory_rules = [r for r in rules if r.category == "memory"]
    
    # Language-specific complexity thresholds
    complexity_thresholds = {
        'java': 10,
        'python': 8,
        'javascript': 8,
        'typescript': 8,
        'csharp': 10,
        'cpp': 8,
        'go': 8,
        'rust': 8
    }
    
    threshold = complexity_thresholds.get(language, 8)
    
    applied_standards = []
    
    goal = f"""Analyze {language.upper()} code for architectural issues and complexity problems.
    Focus on the following {language}-specific complexity metrics:
    
    COMPLEXITY THRESHOLDS:
    - Cyclomatic complexity threshold: {threshold}
    - Method/Function length analysis
    - Nesting depth assessment
    - Single Responsibility Principle violations
    - Code duplication detection
    - Maintainability concerns
    """
    
    applied_standards.extend([
        f"Cyclomatic Complexity Analysis (threshold: {threshold})",
        "Method/Function Length Analysis",
        "Nesting Depth Assessment", 
        "Single Responsibility Principle Analysis",
        "Code Duplication Detection",
        "Maintainability Assessment"
    ])
    
    if performance_rules:
        goal += f"""
    PERFORMANCE CONCERNS:
    """
        for rule in performance_rules:
            goal += f"- {rule.description}\n"
    
    if error_handling_rules:
        goal += f"""
    ERROR HANDLING:
    """
        for rule in error_handling_rules:
            goal += f"- {rule.description}\n"
    
    if memory_rules:
        goal += f"""
    MEMORY MANAGEMENT:
    """
        for rule in memory_rules:
            goal += f"- {rule.description}\n"
    
    goal += f"""
    ADDITIONAL FOCUS AREAS:
    - Architectural patterns and design issues
    - Testability concerns
    - Code coupling and cohesion
    - Performance bottlenecks
    - Security vulnerabilities
    - Resource management
    """
    
    if framework:
        goal += f"\n- {framework.upper()} framework-specific architectural patterns and best practices"
        applied_standards.append(f"{framework.upper()} Architectural Patterns")
    
    # Add applied standards tracking
    goal += f"""
    
    IMPORTANT: At the end of your analysis, include a section titled "APPLIED STANDARDS" that lists exactly which standards you checked:
    {', '.join(applied_standards)}
    
    Also include a section titled "DETECTED PRINCIPLES" that identifies which architectural and design principles the project is using based on the code patterns you observe. Look for:
    - Single Responsibility Principle (if classes have focused responsibilities)
    - Open/Closed Principle (if code is open for extension, closed for modification)
    - Liskov Substitution Principle (if inheritance is used correctly)
    - Interface Segregation Principle (if interfaces are focused)
    - Dependency Inversion Principle (if dependencies are properly managed)
    - DRY (Don't Repeat Yourself) - if code duplication is minimal
    - KISS (Keep It Simple, Stupid) - if code is simple and straightforward
    - YAGNI (You Aren't Gonna Need It) - if code doesn't have unnecessary complexity
    """
    
    # Build dynamic backstory
    backstory = f"""You are a senior {language.upper()} architect with extensive experience in {language} development.
    You have a deep understanding of clean code principles, SOLID principles, and architectural patterns specific to {language}.
    You can quickly identify code that will be difficult to maintain, test, and extend.
    You provide specific recommendations for refactoring complex code and improving architecture.
    """
    
    if framework:
        backstory += f" You have extensive experience with the {framework.upper()} framework and its architectural patterns."
    
    return Agent(
        role=f"{language.upper()} Architectural & Complexity Analyst",
        goal=goal,
        backstory=backstory,
        verbose=True,
        allow_delegation=False,
        llm=llm,
        max_iter=3
    )

def create_multi_language_complexity_agent():
    """
    Creates a Multi-Language Complexity Agent for projects with multiple languages
    """
    llm = ChatOpenAI(
        model=OPENAI_MODEL_NAME,
        openai_api_key=OPENAI_API_KEY,
        temperature=AGENT_TEMPERATURE
    )
    
    # Get all supported languages
    supported_languages = coding_standards.get_supported_languages()
    
    goal = f"""Analyze code across multiple programming languages for architectural issues and complexity problems.
    
    SUPPORTED LANGUAGES: {', '.join(supported_languages)}
    
    For each language, apply the appropriate complexity metrics:
    """
    
    complexity_thresholds = {
        'java': 10,
        'python': 8,
        'javascript': 8,
        'typescript': 8,
        'csharp': 10,
        'cpp': 8,
        'go': 8,
        'rust': 8
    }
    
    for language in supported_languages:
        threshold = complexity_thresholds.get(language, 8)
        rules = coding_standards.get_rules_for_language(language)
        performance_rules = [r for r in rules if r.category == "performance"]
        error_handling_rules = [r for r in rules if r.category == "error_handling"]
        memory_rules = [r for r in rules if r.category == "memory"]
        
        goal += f"""
    {language.upper()} COMPLEXITY ANALYSIS:
    - Cyclomatic complexity threshold: {threshold}
    - Method/Function length analysis
    - Nesting depth assessment
    - Single Responsibility Principle violations
    """
        
        if performance_rules:
            goal += f"    - Performance concerns: {', '.join([r.description for r in performance_rules[:2]])}\n"
        
        if error_handling_rules:
            goal += f"    - Error handling: {', '.join([r.description for r in error_handling_rules[:2]])}\n"
        
        if memory_rules:
            goal += f"    - Memory management: {', '.join([r.description for r in memory_rules[:2]])}\n"
    
    goal += """
    ADDITIONAL FOCUS AREAS:
    - Cross-language architectural consistency
    - Language-specific complexity patterns
    - Framework-specific architectural concerns
    - Overall project architecture assessment
    - Inter-language coupling and dependencies
    - Performance bottlenecks across languages
    - Security vulnerabilities across the codebase
    """
    
    backstory = f"""You are a senior software architect with extensive experience across multiple programming languages.
    You have deep knowledge of architectural patterns and complexity analysis for: {', '.join(supported_languages)}.
    You understand the nuances of each language's complexity patterns and can provide language-specific feedback.
    You can identify architectural issues across different languages and provide specific recommendations for improvement.
    You have expertise in clean code principles, SOLID principles, and architectural patterns across multiple languages.
    """
    
    return Agent(
        role="Multi-Language Architectural & Complexity Analyst",
        goal=goal,
        backstory=backstory,
        verbose=True,
        allow_delegation=False,
        llm=llm,
        max_iter=3
    )
