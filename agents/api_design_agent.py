"""
API Design Analysis Agent - API Design and Interface Analysis
Analyzes code for API design quality, interface consistency, and API best practices across multiple languages
"""
from crewai import Agent
from langchain_openai import ChatOpenAI
from config_universal import OPENAI_API_KEY, OPENAI_MODEL_NAME, AGENT_TEMPERATURE
from coding_standards import coding_standards, SeverityLevel
from typing import List, Dict, Optional

def create_api_design_agent(language: str, framework: Optional[str] = None):
    """
    Creates an API Design Analysis Agent that adapts to different programming languages
    """
    llm = ChatOpenAI(
        model=OPENAI_MODEL_NAME,
        openai_api_key=OPENAI_API_KEY,
        temperature=AGENT_TEMPERATURE
    )
    
    # Language-specific API design concerns
    api_patterns = {
        'java': [
            'REST API design patterns',
            'Spring Boot API conventions',
            'OpenAPI/Swagger documentation',
            'API versioning strategies',
            'Error handling patterns',
            'Authentication and authorization',
            'API rate limiting',
            'API security best practices'
        ],
        'python': [
            'FastAPI/Django REST API design',
            'Flask API conventions',
            'OpenAPI/Swagger documentation',
            'API versioning strategies',
            'Error handling patterns',
            'Authentication and authorization',
            'API rate limiting',
            'API security best practices'
        ],
        'javascript': [
            'Express.js API design',
            'Node.js API conventions',
            'OpenAPI/Swagger documentation',
            'API versioning strategies',
            'Error handling patterns',
            'Authentication and authorization',
            'API rate limiting',
            'API security best practices'
        ],
        'typescript': [
            'Express.js API design with TypeScript',
            'Node.js API conventions',
            'OpenAPI/Swagger documentation',
            'API versioning strategies',
            'Error handling patterns',
            'Authentication and authorization',
            'API rate limiting',
            'API security best practices'
        ],
        'csharp': [
            'ASP.NET Core API design',
            '.NET API conventions',
            'OpenAPI/Swagger documentation',
            'API versioning strategies',
            'Error handling patterns',
            'Authentication and authorization',
            'API rate limiting',
            'API security best practices'
        ],
        'cpp': [
            'REST API design patterns',
            'API documentation standards',
            'API versioning strategies',
            'Error handling patterns',
            'Authentication and authorization',
            'API rate limiting',
            'API security best practices',
            'Performance optimization'
        ],
        'go': [
            'Gin/Echo API design',
            'Go API conventions',
            'OpenAPI/Swagger documentation',
            'API versioning strategies',
            'Error handling patterns',
            'Authentication and authorization',
            'API rate limiting',
            'API security best practices'
        ],
        'rust': [
            'Actix-web/Rocket API design',
            'Rust API conventions',
            'OpenAPI/Swagger documentation',
            'API versioning strategies',
            'Error handling patterns',
            'Authentication and authorization',
            'API rate limiting',
            'API security best practices'
        ]
    }
    
    language_api = api_patterns.get(language, api_patterns['java'])
    
    goal = f"""Analyze {language.upper()} code for API design quality, interface consistency, and API best practices.
    Focus on the following {language}-specific API design concerns:
    
    API DESIGN PATTERNS:
    """
    
    for concern in language_api:
        goal += f"- {concern}\n"
    
    goal += f"""
    API BEST PRACTICES:
    - RESTful API design principles
    - API naming conventions
    - HTTP status code usage
    - Request/response format consistency
    - API documentation quality
    - Error handling and messaging
    - Authentication and authorization
    - API versioning strategies
    """
    
    if framework:
        goal += f"""
    {framework.upper()} API CONCERNS:
    - Framework-specific API patterns
    - Framework API conventions
    - Framework security considerations
    - Framework API optimization
    """
    
    goal += """
    ADDITIONAL FOCUS AREAS:
    - API consistency across endpoints
    - API documentation completeness
    - API security implementation
    - API performance considerations
    - API testing strategies
    - API monitoring and logging
    - API error handling
    - API versioning and backward compatibility
    """
    
    backstory = f"""You are a senior API architect with 10+ years of experience in {language.upper()} API design.
    You have deep knowledge of RESTful API design, API security, and API best practices.
    You have experience with API documentation, API testing, and API performance optimization.
    You can identify API design issues that could impact usability, security, or maintainability.
    You provide specific, actionable recommendations for improving API design and implementation.
    """
    
    if framework:
        backstory += f" You have extensive experience designing APIs with {framework.upper()} and understand framework-specific API patterns."
    
    return Agent(
        role=f"{language.upper()} API Design Analysis Expert",
        goal=goal,
        backstory=backstory,
        verbose=True,
        allow_delegation=False,
        llm=llm,
        max_iter=3
    )

def create_multi_language_api_design_agent():
    """
    Creates a Multi-Language API Design Agent for projects with multiple languages
    """
    llm = ChatOpenAI(
        model=OPENAI_MODEL_NAME,
        openai_api_key=OPENAI_API_KEY,
        temperature=AGENT_TEMPERATURE
    )
    
    supported_languages = coding_standards.get_supported_languages()
    
    goal = f"""Analyze code across multiple programming languages for API design quality, interface consistency, and API best practices.
    
    SUPPORTED LANGUAGES: {', '.join(supported_languages)}
    
    For each language, focus on language-specific API design concerns:
    """
    
    api_patterns = {
        'java': ['Spring Boot APIs', 'RESTful design', 'OpenAPI docs', 'Security patterns'],
        'python': ['FastAPI/Django APIs', 'RESTful design', 'OpenAPI docs', 'Security patterns'],
        'javascript': ['Express.js APIs', 'RESTful design', 'OpenAPI docs', 'Security patterns'],
        'typescript': ['Express.js APIs', 'RESTful design', 'OpenAPI docs', 'Security patterns'],
        'csharp': ['ASP.NET Core APIs', 'RESTful design', 'OpenAPI docs', 'Security patterns'],
        'cpp': ['REST APIs', 'API design', 'Documentation', 'Security patterns'],
        'go': ['Gin/Echo APIs', 'RESTful design', 'OpenAPI docs', 'Security patterns'],
        'rust': ['Actix-web APIs', 'RESTful design', 'OpenAPI docs', 'Security patterns']
    }
    
    for language in supported_languages:
        patterns = api_patterns.get(language, ['General API issues'])
        goal += f"""
    {language.upper()} API DESIGN:
    - {', '.join(patterns)}
    """
    
    goal += """
    CROSS-LANGUAGE API CONCERNS:
    - API consistency across languages
    - API documentation standards
    - API security implementation
    - API performance optimization
    - API testing strategies
    - API monitoring and logging
    - API error handling
    - API versioning and compatibility
    """
    
    backstory = f"""You are a senior API architect with extensive experience across multiple programming languages.
    You have deep knowledge of API design and implementation for: {', '.join(supported_languages)}.
    You understand cross-language API concerns and can identify API issues that span multiple languages.
    You have experience with API documentation, API testing, and API performance optimization across different technology stacks.
    You can provide comprehensive API recommendations for multi-language projects.
    """
    
    return Agent(
        role="Multi-Language API Design Analysis Expert",
        goal=goal,
        backstory=backstory,
        verbose=True,
        allow_delegation=False,
        llm=llm,
        max_iter=3
    )
