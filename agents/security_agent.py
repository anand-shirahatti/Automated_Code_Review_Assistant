"""
Security Analysis Agent - Vulnerability Detection and Security Best Practices
Analyzes code for security vulnerabilities and security best practices across multiple languages
"""
from crewai import Agent
from langchain_openai import ChatOpenAI
from config_universal import OPENAI_API_KEY, OPENAI_MODEL_NAME, AGENT_TEMPERATURE
from coding_standards import coding_standards, SeverityLevel
from typing import List, Dict, Optional

def create_security_agent(language: str, framework: Optional[str] = None):
    """
    Creates a Security Analysis Agent that adapts to different programming languages
    """
    llm = ChatOpenAI(
        model=OPENAI_MODEL_NAME,
        openai_api_key=OPENAI_API_KEY,
        temperature=AGENT_TEMPERATURE
    )
    
    # Language-specific security concerns
    security_patterns = {
        'java': [
            'SQL injection vulnerabilities',
            'Cross-site scripting (XSS)',
            'Authentication bypass',
            'Insecure deserialization',
            'XML external entity (XXE) attacks',
            'Path traversal vulnerabilities',
            'Insecure random number generation',
            'Hardcoded credentials'
        ],
        'python': [
            'Code injection vulnerabilities',
            'Pickle deserialization attacks',
            'Path traversal vulnerabilities',
            'SQL injection in Django/Flask',
            'Cross-site scripting (XSS)',
            'Insecure file operations',
            'Hardcoded secrets',
            'Insecure HTTP connections'
        ],
        'javascript': [
            'Cross-site scripting (XSS)',
            'Cross-site request forgery (CSRF)',
            'Prototype pollution',
            'Insecure direct object references',
            'Insecure authentication',
            'Client-side security issues',
            'Insecure data storage',
            'Man-in-the-middle attacks'
        ],
        'csharp': [
            'SQL injection vulnerabilities',
            'Cross-site scripting (XSS)',
            'Insecure deserialization',
            'Authentication bypass',
            'Path traversal vulnerabilities',
            'Insecure file operations',
            'Hardcoded credentials',
            'Insecure HTTP connections'
        ],
        'cpp': [
            'Buffer overflow vulnerabilities',
            'Memory corruption',
            'Integer overflow',
            'Use-after-free vulnerabilities',
            'Double-free vulnerabilities',
            'Format string vulnerabilities',
            'Insecure file operations',
            'Hardcoded credentials'
        ],
        'go': [
            'SQL injection vulnerabilities',
            'Cross-site scripting (XSS)',
            'Insecure deserialization',
            'Path traversal vulnerabilities',
            'Insecure file operations',
            'Hardcoded secrets',
            'Insecure HTTP connections',
            'Race conditions'
        ],
        'rust': [
            'Memory safety issues',
            'Unsafe code blocks',
            'Data race conditions',
            'Integer overflow',
            'Insecure file operations',
            'Hardcoded secrets',
            'Insecure HTTP connections',
            'Panic handling'
        ]
    }
    
    language_security = security_patterns.get(language, security_patterns['java'])
    
    goal = f"""Analyze {language.upper()} code for security vulnerabilities and security best practices.
    Focus on the following {language}-specific security concerns:
    
    SECURITY VULNERABILITIES:
    """
    
    for concern in language_security:
        goal += f"- {concern}\n"
    
    goal += f"""
    SECURITY BEST PRACTICES:
    - Input validation and sanitization
    - Authentication and authorization
    - Data encryption and protection
    - Secure communication protocols
    - Error handling and logging
    - Dependency security
    - Configuration security
    - Access control mechanisms
    """
    
    if framework:
        goal += f"""
    {framework.upper()} SECURITY CONCERNS:
    - Framework-specific vulnerabilities
    - Security configuration issues
    - Framework security best practices
    - Framework-specific attack vectors
    """
    
    goal += """
    ADDITIONAL FOCUS AREAS:
    - OWASP Top 10 compliance
    - Security code patterns
    - Vulnerability assessment
    - Security testing recommendations
    - Threat modeling considerations
    - Security documentation gaps
    """
    
    backstory = f"""You are a senior security engineer with 10+ years of experience in {language.upper()} security.
    You have deep knowledge of security vulnerabilities, attack vectors, and defensive programming techniques.
    You have experience with security frameworks, penetration testing, and secure coding practices.
    You can identify security issues that could lead to data breaches, system compromises, or other security incidents.
    You provide specific, actionable recommendations for improving code security.
    """
    
    if framework:
        backstory += f" You have extensive experience securing {framework.upper()} applications and understand framework-specific security concerns."
    
    return Agent(
        role=f"{language.upper()} Security Analysis Expert",
        goal=goal,
        backstory=backstory,
        verbose=True,
        allow_delegation=False,
        llm=llm,
        max_iter=3
    )

def create_multi_language_security_agent():
    """
    Creates a Multi-Language Security Agent for projects with multiple languages
    """
    llm = ChatOpenAI(
        model=OPENAI_MODEL_NAME,
        openai_api_key=OPENAI_API_KEY,
        temperature=AGENT_TEMPERATURE
    )
    
    supported_languages = coding_standards.get_supported_languages()
    
    goal = f"""Analyze code across multiple programming languages for security vulnerabilities and security best practices.
    
    SUPPORTED LANGUAGES: {', '.join(supported_languages)}
    
    For each language, focus on language-specific security concerns:
    """
    
    security_patterns = {
        'java': ['SQL injection', 'XSS', 'Authentication bypass', 'Insecure deserialization'],
        'python': ['Code injection', 'Pickle attacks', 'Path traversal', 'Hardcoded secrets'],
        'javascript': ['XSS', 'CSRF', 'Prototype pollution', 'Client-side security'],
        'typescript': ['XSS', 'CSRF', 'Type safety', 'Client-side security'],
        'csharp': ['SQL injection', 'XSS', 'Insecure deserialization', 'Authentication bypass'],
        'cpp': ['Buffer overflow', 'Memory corruption', 'Integer overflow', 'Use-after-free'],
        'go': ['SQL injection', 'XSS', 'Race conditions', 'Insecure deserialization'],
        'rust': ['Memory safety', 'Unsafe code', 'Data races', 'Integer overflow']
    }
    
    for language in supported_languages:
        patterns = security_patterns.get(language, ['General security issues'])
        goal += f"""
    {language.upper()} SECURITY:
    - {', '.join(patterns)}
    """
    
    goal += """
    CROSS-LANGUAGE SECURITY CONCERNS:
    - API security across languages
    - Data flow security
    - Authentication consistency
    - Authorization patterns
    - Encryption standards
    - Logging and monitoring
    - Error handling security
    - Configuration security
    """
    
    backstory = f"""You are a senior security architect with extensive experience across multiple programming languages.
    You have deep knowledge of security vulnerabilities and defensive programming techniques for: {', '.join(supported_languages)}.
    You understand cross-language security concerns and can identify security issues that span multiple languages.
    You have experience with security frameworks, penetration testing, and secure coding practices across different technology stacks.
    You can provide comprehensive security recommendations for multi-language projects.
    """
    
    return Agent(
        role="Multi-Language Security Analysis Expert",
        goal=goal,
        backstory=backstory,
        verbose=True,
        allow_delegation=False,
        llm=llm,
        max_iter=3
    )
