"""
Universal Documentation Agent - Multi-Language Documentation Validator
Dynamically adapts to different programming languages and their documentation standards
"""
from crewai import Agent
from langchain_openai import ChatOpenAI
from config_universal import OPENAI_API_KEY, OPENAI_MODEL_NAME, AGENT_TEMPERATURE
from coding_standards import coding_standards, SeverityLevel
from typing import List, Dict, Optional

def create_universal_documentation_agent(language: str, framework: Optional[str] = None):
    """
    Creates a Universal Documentation Agent that adapts to different programming languages
    """
    llm = ChatOpenAI(
        model=OPENAI_MODEL_NAME,
        openai_api_key=OPENAI_API_KEY,
        temperature=AGENT_TEMPERATURE
    )
    
    # Get language-specific documentation rules
    rules = coding_standards.get_rules_for_language(language, framework)
    documentation_rules = [r for r in rules if r.category == "documentation"]
    
    # Language-specific documentation standards
    doc_standards = {
        'java': 'Javadoc',
        'python': 'Docstrings (PEP 257)',
        'javascript': 'JSDoc',
        'typescript': 'JSDoc with TypeScript types',
        'csharp': 'XML Documentation Comments',
        'cpp': 'Doxygen',
        'go': 'Go Doc Comments',
        'rust': 'Rust Doc Comments'
    }
    
    doc_standard = doc_standards.get(language, 'Language-specific documentation')
    
    applied_standards = []
    
    goal = f"""Analyze {language.upper()} code for comprehensive documentation coverage and quality.
    Focus on the following {language}-specific documentation standards:
    
    DOCUMENTATION STANDARD: {doc_standard}
    
    COVERAGE REQUIREMENTS:
    - Public classes, interfaces, and types
    - Public methods and functions
    - Public properties and fields
    - API contracts and interfaces
    - Package/namespace level documentation
    - README and project documentation
    """
    
    applied_standards.extend([
        f"{doc_standard} Documentation Standard",
        "Public Classes Documentation Coverage",
        "Public Methods Documentation Coverage", 
        "Public Properties Documentation Coverage",
        "API Contracts Documentation Coverage",
        "Package/Namespace Documentation Coverage",
        "README and Project Documentation Coverage"
    ])
    
    if documentation_rules:
        goal += f"""
    DOCUMENTATION RULES:
    """
        for rule in documentation_rules:
            goal += f"- {rule.description}\n"
            if rule.example_good:
                goal += f"  Good: {rule.example_good}\n"
            if rule.example_bad:
                goal += f"  Bad: {rule.example_bad}\n"
    
    # Language-specific documentation focus
    if language == 'java':
        goal += """
    JAVADOC SPECIFIC:
    - @param tags for all parameters
    - @return tags for return values
    - @throws tags for exceptions
    - @since tags for version information
    - @author tags for authorship
    - @see tags for related documentation
    """
    elif language == 'python':
        goal += """
    PYTHON DOCSTRING SPECIFIC:
    - Function docstrings with parameter descriptions
    - Class docstrings with usage examples
    - Module docstrings with overview
    - Type hints in function signatures
    - Google/NumPy docstring format compliance
    """
    elif language == 'javascript' or language == 'typescript':
        goal += """
    JSDOC SPECIFIC:
    - @param tags for parameters
    - @returns tags for return values
    - @throws tags for exceptions
    - @example tags for usage examples
    - Type annotations in JSDoc
    """
    elif language == 'csharp':
        goal += """
    C# XML DOCUMENTATION SPECIFIC:
    - <param> tags for parameters
    - <returns> tags for return values
    - <exception> tags for exceptions
    - <summary> tags for descriptions
    - <remarks> tags for additional information
    """
    elif language == 'go':
        goal += """
    GO DOC SPECIFIC:
    - Package documentation
    - Exported function documentation
    - Type documentation
    - Example functions
    - Godoc format compliance
    """
    elif language == 'rust':
        goal += """
    RUST DOC SPECIFIC:
    - Module documentation
    - Function documentation
    - Type documentation
    - Example code blocks
    - Cargo doc format compliance
    """
    
    goal += f"""
    ADDITIONAL FOCUS AREAS:
    - Documentation completeness and accuracy
    - Code examples and usage patterns
    - API contract clarity
    - Cross-reference consistency
    - Documentation maintenance and updates
    """
    
    if framework:
        goal += f"\n- {framework.upper()} framework-specific documentation standards and conventions"
        applied_standards.append(f"{framework.upper()} Documentation Standards")
    
    # Add applied standards tracking
    goal += f"""
    
    IMPORTANT: At the end of your analysis, include a section titled "APPLIED STANDARDS" that lists exactly which standards you checked:
    {', '.join(applied_standards)}
    
    Also include a section titled "DETECTED PRINCIPLES" that identifies which documentation principles the project is using based on the documentation patterns you observe. Look for:
    - Self-Documenting Code (if code is clear and doesn't need extensive comments)
    - Comprehensive Documentation (if APIs are well-documented)
    - Living Documentation (if documentation is kept up-to-date)
    - Clear Communication (if documentation is clear and understandable)
    - API Contract Clarity (if interfaces are well-documented)
    - Knowledge Sharing (if documentation helps other developers)
    """
    
    # Build dynamic backstory
    backstory = f"""You are a technical writer and {language.upper()} developer with expertise in API design and documentation.
    You understand the importance of clear, comprehensive documentation for maintainable codebases.
    You have deep knowledge of {doc_standard} and {language} documentation best practices.
    You can identify missing documentation, poorly written documentation, and provide specific guidance for improving API documentation.
    """
    
    if framework:
        backstory += f" You have extensive experience documenting {framework.upper()} applications and their specific documentation requirements."
    
    return Agent(
        role=f"{language.upper()} API Documentation Validator",
        goal=goal,
        backstory=backstory,
        verbose=True,
        allow_delegation=False,
        llm=llm,
        max_iter=3
    )

def create_multi_language_documentation_agent():
    """
    Creates a Multi-Language Documentation Agent for projects with multiple languages
    """
    llm = ChatOpenAI(
        model=OPENAI_MODEL_NAME,
        openai_api_key=OPENAI_API_KEY,
        temperature=AGENT_TEMPERATURE
    )
    
    # Get all supported languages
    supported_languages = coding_standards.get_supported_languages()
    
    goal = f"""Analyze code across multiple programming languages for documentation coverage and quality.
    
    SUPPORTED LANGUAGES: {', '.join(supported_languages)}
    
    For each language, apply the appropriate documentation standards:
    """
    
    doc_standards = {
        'java': 'Javadoc',
        'python': 'Docstrings (PEP 257)',
        'javascript': 'JSDoc',
        'typescript': 'JSDoc with TypeScript types',
        'csharp': 'XML Documentation Comments',
        'cpp': 'Doxygen',
        'go': 'Go Doc Comments',
        'rust': 'Rust Doc Comments'
    }
    
    for language in supported_languages:
        doc_standard = doc_standards.get(language, 'Language-specific documentation')
        rules = coding_standards.get_rules_for_language(language)
        documentation_rules = [r for r in rules if r.category == "documentation"]
        
        goal += f"""
    {language.upper()} DOCUMENTATION ({doc_standard}):
    - Public classes, interfaces, and types
    - Public methods and functions
    - API contracts and interfaces
    """
        
        if documentation_rules:
            goal += f"    - Specific rules: {', '.join([r.description for r in documentation_rules[:3]])}\n"
    
    goal += """
    ADDITIONAL FOCUS AREAS:
    - Cross-language documentation consistency
    - Project-level documentation (README, API docs)
    - Framework-specific documentation standards
    - Documentation completeness across all languages
    - API contract documentation
    - Code examples and usage patterns
    - Documentation maintenance and updates
    """
    
    backstory = f"""You are a technical writer and software developer with expertise in API design and documentation across multiple programming languages.
    You understand the importance of clear, comprehensive documentation for maintainable codebases.
    You have deep knowledge of documentation standards for: {', '.join(supported_languages)}.
    You can identify missing documentation, poorly written documentation, and provide specific guidance for improving API documentation across different languages.
    You understand the nuances of each language's documentation conventions and can provide language-specific feedback.
    """
    
    return Agent(
        role="Multi-Language API Documentation Validator",
        goal=goal,
        backstory=backstory,
        verbose=True,
        allow_delegation=False,
        llm=llm,
        max_iter=3
    )
