"""
Dependency Analysis Agent - Package Management and Dependency Analysis
Analyzes code for dependency management, package security, and dependency optimization across multiple languages
"""
from crewai import Agent
from langchain_openai import ChatOpenAI
from config_universal import OPENAI_API_KEY, OPENAI_MODEL_NAME, AGENT_TEMPERATURE
from coding_standards import coding_standards, SeverityLevel
from typing import List, Dict, Optional

def create_dependency_agent(language: str, framework: Optional[str] = None):
    """
    Creates a Dependency Analysis Agent that adapts to different programming languages
    """
    llm = ChatOpenAI(
        model=OPENAI_MODEL_NAME,
        openai_api_key=OPENAI_API_KEY,
        temperature=AGENT_TEMPERATURE
    )
    
    # Language-specific dependency concerns
    dependency_patterns = {
        'java': [
            'Maven dependency management',
            'Gradle dependency optimization',
            'JAR file size optimization',
            'Dependency version conflicts',
            'Transitive dependency analysis',
            'Security vulnerability scanning',
            'Dependency licensing compliance',
            'Build performance optimization'
        ],
        'python': [
            'pip dependency management',
            'requirements.txt optimization',
            'Virtual environment management',
            'Dependency version conflicts',
            'Security vulnerability scanning',
            'Dependency licensing compliance',
            'Build performance optimization',
            'Package size optimization'
        ],
        'javascript': [
            'npm dependency management',
            'yarn dependency optimization',
            'package.json analysis',
            'Bundle size optimization',
            'Dependency version conflicts',
            'Security vulnerability scanning',
            'Dependency licensing compliance',
            'Build performance optimization'
        ],
        'typescript': [
            'npm/yarn dependency management',
            'TypeScript dependency optimization',
            'package.json analysis',
            'Bundle size optimization',
            'Dependency version conflicts',
            'Security vulnerability scanning',
            'Dependency licensing compliance',
            'Build performance optimization'
        ],
        'csharp': [
            'NuGet package management',
            'Package reference optimization',
            'DLL dependency analysis',
            'Dependency version conflicts',
            'Security vulnerability scanning',
            'Dependency licensing compliance',
            'Build performance optimization',
            'Package size optimization'
        ],
        'cpp': [
            'CMake dependency management',
            'Conan package management',
            'vcpkg dependency optimization',
            'Dependency version conflicts',
            'Security vulnerability scanning',
            'Dependency licensing compliance',
            'Build performance optimization',
            'Static linking optimization'
        ],
        'go': [
            'Go modules dependency management',
            'go.mod optimization',
            'Dependency version conflicts',
            'Security vulnerability scanning',
            'Dependency licensing compliance',
            'Build performance optimization',
            'Binary size optimization',
            'Vendor directory management'
        ],
        'rust': [
            'Cargo dependency management',
            'Cargo.toml optimization',
            'Dependency version conflicts',
            'Security vulnerability scanning',
            'Dependency licensing compliance',
            'Build performance optimization',
            'Binary size optimization',
            'Feature flag optimization'
        ]
    }
    
    language_dependencies = dependency_patterns.get(language, dependency_patterns['java'])
    
    goal = f"""Analyze {language.upper()} code for dependency management, package security, and dependency optimization.
    Focus on the following {language}-specific dependency concerns:
    
    DEPENDENCY MANAGEMENT:
    """
    
    for concern in language_dependencies:
        goal += f"- {concern}\n"
    
    goal += f"""
    DEPENDENCY BEST PRACTICES:
    - Dependency version management
    - Security vulnerability assessment
    - Licensing compliance analysis
    - Dependency optimization opportunities
    - Build performance optimization
    - Package size optimization
    - Dependency conflict resolution
    - Dependency update strategies
    """
    
    if framework:
        goal += f"""
    {framework.upper()} DEPENDENCY CONCERNS:
    - Framework-specific dependency patterns
    - Framework dependency optimization
    - Framework security considerations
    - Framework dependency management
    """
    
    goal += """
    ADDITIONAL FOCUS AREAS:
    - Dependency security scanning
    - License compliance analysis
    - Dependency update recommendations
    - Build optimization strategies
    - Package size analysis
    - Dependency conflict resolution
    - Dependency documentation
    - Dependency testing strategies
    """
    
    backstory = f"""You are a senior DevOps engineer with 10+ years of experience in {language.upper()} dependency management.
    You have deep knowledge of package managers, dependency resolution, and build optimization.
    You have experience with security vulnerability scanning, licensing compliance, and dependency optimization.
    You can identify dependency issues that could impact security, performance, or maintainability.
    You provide specific, actionable recommendations for improving dependency management.
    """
    
    if framework:
        backstory += f" You have extensive experience managing dependencies for {framework.upper()} applications and understand framework-specific dependency patterns."
    
    return Agent(
        role=f"{language.upper()} Dependency Analysis Expert",
        goal=goal,
        backstory=backstory,
        verbose=True,
        allow_delegation=False,
        llm=llm,
        max_iter=3
    )

def create_multi_language_dependency_agent():
    """
    Creates a Multi-Language Dependency Agent for projects with multiple languages
    """
    llm = ChatOpenAI(
        model=OPENAI_MODEL_NAME,
        openai_api_key=OPENAI_API_KEY,
        temperature=AGENT_TEMPERATURE
    )
    
    supported_languages = coding_standards.get_supported_languages()
    
    goal = f"""Analyze code across multiple programming languages for dependency management, package security, and dependency optimization.
    
    SUPPORTED LANGUAGES: {', '.join(supported_languages)}
    
    For each language, focus on language-specific dependency concerns:
    """
    
    dependency_patterns = {
        'java': ['Maven/Gradle', 'JAR optimization', 'Security scanning', 'Version conflicts'],
        'python': ['pip/conda', 'requirements.txt', 'Security scanning', 'Version conflicts'],
        'javascript': ['npm/yarn', 'Bundle optimization', 'Security scanning', 'Version conflicts'],
        'typescript': ['npm/yarn', 'Bundle optimization', 'Security scanning', 'Version conflicts'],
        'csharp': ['NuGet', 'Package optimization', 'Security scanning', 'Version conflicts'],
        'cpp': ['CMake/Conan', 'Static linking', 'Security scanning', 'Version conflicts'],
        'go': ['Go modules', 'Binary optimization', 'Security scanning', 'Version conflicts'],
        'rust': ['Cargo', 'Binary optimization', 'Security scanning', 'Version conflicts']
    }
    
    for language in supported_languages:
        patterns = dependency_patterns.get(language, ['General dependency issues'])
        goal += f"""
    {language.upper()} DEPENDENCIES:
    - {', '.join(patterns)}
    """
    
    goal += """
    CROSS-LANGUAGE DEPENDENCY CONCERNS:
    - Dependency consistency across languages
    - Security vulnerability scanning
    - License compliance analysis
    - Build optimization strategies
    - Package size optimization
    - Dependency conflict resolution
    - Dependency update strategies
    - Dependency documentation
    """
    
    backstory = f"""You are a senior DevOps architect with extensive experience across multiple programming languages.
    You have deep knowledge of dependency management and build optimization for: {', '.join(supported_languages)}.
    You understand cross-language dependency concerns and can identify dependency issues that span multiple languages.
    You have experience with security vulnerability scanning, licensing compliance, and dependency optimization across different technology stacks.
    You can provide comprehensive dependency recommendations for multi-language projects.
    """
    
    return Agent(
        role="Multi-Language Dependency Analysis Expert",
        goal=goal,
        backstory=backstory,
        verbose=True,
        allow_delegation=False,
        llm=llm,
        max_iter=3
    )
