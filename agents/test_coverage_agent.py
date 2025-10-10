"""
Test Coverage Analysis Agent - Testing Quality and Coverage Analysis
Analyzes code for test coverage, testing best practices, and test quality across multiple languages
"""
from crewai import Agent
from langchain_openai import ChatOpenAI
from config_universal import OPENAI_API_KEY, OPENAI_MODEL_NAME, AGENT_TEMPERATURE
from coding_standards import coding_standards, SeverityLevel
from typing import List, Dict, Optional

def create_test_coverage_agent(language: str, framework: Optional[str] = None):
    """
    Creates a Test Coverage Analysis Agent that adapts to different programming languages
    """
    llm = ChatOpenAI(
        model=OPENAI_MODEL_NAME,
        openai_api_key=OPENAI_API_KEY,
        temperature=AGENT_TEMPERATURE
    )
    
    # Language-specific testing concerns
    testing_patterns = {
        'java': [
            'JUnit test coverage',
            'Mockito mocking patterns',
            'Test-driven development (TDD)',
            'Integration testing',
            'Unit test quality',
            'Test data management',
            'Test performance',
            'Test maintainability'
        ],
        'python': [
            'pytest test coverage',
            'unittest patterns',
            'Test-driven development (TDD)',
            'Integration testing',
            'Unit test quality',
            'Test data management',
            'Test performance',
            'Test maintainability'
        ],
        'javascript': [
            'Jest test coverage',
            'Mocha/Chai patterns',
            'Test-driven development (TDD)',
            'Integration testing',
            'Unit test quality',
            'Test data management',
            'Test performance',
            'Test maintainability'
        ],
        'typescript': [
            'Jest test coverage with TypeScript',
            'Test type safety',
            'Test-driven development (TDD)',
            'Integration testing',
            'Unit test quality',
            'Test data management',
            'Test performance',
            'Test maintainability'
        ],
        'csharp': [
            'NUnit/xUnit test coverage',
            'Moq mocking patterns',
            'Test-driven development (TDD)',
            'Integration testing',
            'Unit test quality',
            'Test data management',
            'Test performance',
            'Test maintainability'
        ],
        'cpp': [
            'Google Test coverage',
            'Catch2 patterns',
            'Test-driven development (TDD)',
            'Integration testing',
            'Unit test quality',
            'Test data management',
            'Test performance',
            'Test maintainability'
        ],
        'go': [
            'Go testing coverage',
            'Test-driven development (TDD)',
            'Integration testing',
            'Unit test quality',
            'Test data management',
            'Test performance',
            'Test maintainability',
            'Benchmark testing'
        ],
        'rust': [
            'Rust testing coverage',
            'Test-driven development (TDD)',
            'Integration testing',
            'Unit test quality',
            'Test data management',
            'Test performance',
            'Test maintainability',
            'Property-based testing'
        ]
    }
    
    language_testing = testing_patterns.get(language, testing_patterns['java'])
    
    goal = f"""Analyze {language.upper()} code for test coverage, testing quality, and testing best practices.
    Focus on the following {language}-specific testing concerns:
    
    TESTING COVERAGE:
    """
    
    for concern in language_testing:
        goal += f"- {concern}\n"
    
    goal += f"""
    TESTING BEST PRACTICES:
    - Test coverage percentage analysis
    - Unit test quality assessment
    - Integration test coverage
    - Test data management
    - Test performance optimization
    - Test maintainability
    - Test documentation
    - Test automation strategies
    """
    
    if framework:
        goal += f"""
    {framework.upper()} TESTING CONCERNS:
    - Framework-specific testing patterns
    - Framework testing utilities
    - Framework testing best practices
    - Framework testing coverage
    """
    
    goal += """
    ADDITIONAL FOCUS AREAS:
    - Test-driven development (TDD) compliance
    - Behavior-driven development (BDD) patterns
    - Test pyramid analysis
    - Test isolation and independence
    - Test readability and maintainability
    - Test performance and execution time
    - Test documentation and naming
    - Test automation and CI/CD integration
    """
    
    backstory = f"""You are a senior test engineer with 10+ years of experience in {language.upper()} testing.
    You have deep knowledge of testing frameworks, test patterns, and quality assurance practices.
    You have experience with test-driven development, behavior-driven development, and automated testing.
    You can identify testing gaps, test quality issues, and testing best practices.
    You provide specific, actionable recommendations for improving test coverage and test quality.
    """
    
    if framework:
        backstory += f" You have extensive experience testing {framework.upper()} applications and understand framework-specific testing patterns."
    
    return Agent(
        role=f"{language.upper()} Test Coverage Analysis Expert",
        goal=goal,
        backstory=backstory,
        verbose=True,
        allow_delegation=False,
        llm=llm,
        max_iter=3
    )

def create_multi_language_test_coverage_agent():
    """
    Creates a Multi-Language Test Coverage Agent for projects with multiple languages
    """
    llm = ChatOpenAI(
        model=OPENAI_MODEL_NAME,
        openai_api_key=OPENAI_API_KEY,
        temperature=AGENT_TEMPERATURE
    )
    
    supported_languages = coding_standards.get_supported_languages()
    
    goal = f"""Analyze code across multiple programming languages for test coverage, testing quality, and testing best practices.
    
    SUPPORTED LANGUAGES: {', '.join(supported_languages)}
    
    For each language, focus on language-specific testing concerns:
    """
    
    testing_patterns = {
        'java': ['JUnit coverage', 'Mockito patterns', 'TDD compliance', 'Integration testing'],
        'python': ['pytest coverage', 'unittest patterns', 'TDD compliance', 'Integration testing'],
        'javascript': ['Jest coverage', 'Mocha patterns', 'TDD compliance', 'Integration testing'],
        'typescript': ['Jest coverage', 'Type safety testing', 'TDD compliance', 'Integration testing'],
        'csharp': ['NUnit/xUnit coverage', 'Moq patterns', 'TDD compliance', 'Integration testing'],
        'cpp': ['Google Test coverage', 'Catch2 patterns', 'TDD compliance', 'Integration testing'],
        'go': ['Go testing coverage', 'TDD compliance', 'Integration testing', 'Benchmark testing'],
        'rust': ['Rust testing coverage', 'TDD compliance', 'Integration testing', 'Property-based testing']
    }
    
    for language in supported_languages:
        patterns = testing_patterns.get(language, ['General testing issues'])
        goal += f"""
    {language.upper()} TESTING:
    - {', '.join(patterns)}
    """
    
    goal += """
    CROSS-LANGUAGE TESTING CONCERNS:
    - Test coverage consistency across languages
    - Integration testing across languages
    - Test data management
    - Test automation strategies
    - Test performance optimization
    - Test maintainability
    - Test documentation standards
    - Test CI/CD integration
    """
    
    backstory = f"""You are a senior test architect with extensive experience across multiple programming languages.
    You have deep knowledge of testing frameworks and quality assurance practices for: {', '.join(supported_languages)}.
    You understand cross-language testing concerns and can identify testing issues that span multiple languages.
    You have experience with test-driven development, behavior-driven development, and automated testing across different technology stacks.
    You can provide comprehensive testing recommendations for multi-language projects.
    """
    
    return Agent(
        role="Multi-Language Test Coverage Analysis Expert",
        goal=goal,
        backstory=backstory,
        verbose=True,
        allow_delegation=False,
        llm=llm,
        max_iter=3
    )
