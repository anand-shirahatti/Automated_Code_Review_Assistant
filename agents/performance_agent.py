"""
Performance Analysis Agent - Optimization and Performance Best Practices
Analyzes code for performance bottlenecks and optimization opportunities across multiple languages
"""
from crewai import Agent
from langchain_openai import ChatOpenAI
from config_universal import OPENAI_API_KEY, OPENAI_MODEL_NAME, AGENT_TEMPERATURE
from coding_standards import coding_standards, SeverityLevel
from typing import List, Dict, Optional

def create_performance_agent(language: str, framework: Optional[str] = None):
    """
    Creates a Performance Analysis Agent that adapts to different programming languages
    """
    llm = ChatOpenAI(
        model=OPENAI_MODEL_NAME,
        openai_api_key=OPENAI_API_KEY,
        temperature=AGENT_TEMPERATURE
    )
    
    # Language-specific performance concerns
    performance_patterns = {
        'java': [
            'Memory leaks and garbage collection',
            'String concatenation in loops',
            'Inefficient collections usage',
            'Database query optimization',
            'Thread pool configuration',
            'JVM tuning opportunities',
            'Caching strategies',
            'I/O operation optimization'
        ],
        'python': [
            'List comprehension vs loops',
            'Global interpreter lock (GIL) issues',
            'Memory usage optimization',
            'Database query optimization',
            'NumPy/Pandas optimization',
            'Async/await usage',
            'Caching with functools',
            'I/O operation optimization'
        ],
        'javascript': [
            'DOM manipulation optimization',
            'Event listener management',
            'Memory leaks prevention',
            'Bundle size optimization',
            'Async operation handling',
            'Caching strategies',
            'Database query optimization',
            'Image and asset optimization'
        ],
        'typescript': [
            'Type checking performance',
            'Bundle size optimization',
            'Tree shaking opportunities',
            'Async operation handling',
            'Memory management',
            'Database query optimization',
            'Caching strategies',
            'Build optimization'
        ],
        'csharp': [
            'Memory management and GC',
            'LINQ query optimization',
            'String manipulation efficiency',
            'Database query optimization',
            'Threading and async patterns',
            'Caching strategies',
            'I/O operation optimization',
            'Resource disposal'
        ],
        'cpp': [
            'Memory allocation optimization',
            'Cache-friendly data structures',
            'Algorithm complexity analysis',
            'Compiler optimization flags',
            'Memory alignment',
            'Branch prediction optimization',
            'SIMD instruction usage',
            'Memory pool management'
        ],
        'go': [
            'Goroutine management',
            'Memory allocation patterns',
            'Garbage collection tuning',
            'Channel usage optimization',
            'Database query optimization',
            'Caching strategies',
            'I/O operation optimization',
            'Profiling opportunities'
        ],
        'rust': [
            'Memory allocation patterns',
            'Ownership and borrowing optimization',
            'Async runtime efficiency',
            'Database query optimization',
            'Caching strategies',
            'I/O operation optimization',
            'Compile-time optimizations',
            'Zero-cost abstractions'
        ]
    }
    
    language_performance = performance_patterns.get(language, performance_patterns['java'])
    
    goal = f"""Analyze {language.upper()} code for performance bottlenecks and optimization opportunities.
    Focus on the following {language}-specific performance concerns:
    
    PERFORMANCE BOTTLENECKS:
    """
    
    for concern in language_performance:
        goal += f"- {concern}\n"
    
    goal += f"""
    OPTIMIZATION OPPORTUNITIES:
    - Algorithm complexity analysis
    - Data structure optimization
    - Memory usage optimization
    - CPU usage optimization
    - I/O operation optimization
    - Database query optimization
    - Caching strategies
    - Concurrency optimization
    """
    
    if framework:
        goal += f"""
    {framework.upper()} PERFORMANCE CONCERNS:
    - Framework-specific performance patterns
    - Framework optimization opportunities
    - Framework configuration tuning
    - Framework-specific bottlenecks
    """
    
    goal += """
    ADDITIONAL FOCUS AREAS:
    - Profiling recommendations
    - Performance testing strategies
    - Scalability considerations
    - Resource utilization analysis
    - Performance monitoring setup
    - Optimization prioritization
    """
    
    backstory = f"""You are a senior performance engineer with 10+ years of experience in {language.upper()} optimization.
    You have deep knowledge of performance bottlenecks, optimization techniques, and profiling tools.
    You have experience with performance testing, load testing, and system optimization.
    You can identify performance issues that could impact user experience, scalability, or resource usage.
    You provide specific, measurable recommendations for improving code performance.
    """
    
    if framework:
        backstory += f" You have extensive experience optimizing {framework.upper()} applications and understand framework-specific performance characteristics."
    
    return Agent(
        role=f"{language.upper()} Performance Analysis Expert",
        goal=goal,
        backstory=backstory,
        verbose=True,
        allow_delegation=False,
        llm=llm,
        max_iter=3
    )

def create_multi_language_performance_agent():
    """
    Creates a Multi-Language Performance Agent for projects with multiple languages
    """
    llm = ChatOpenAI(
        model=OPENAI_MODEL_NAME,
        openai_api_key=OPENAI_API_KEY,
        temperature=AGENT_TEMPERATURE
    )
    
    supported_languages = coding_standards.get_supported_languages()
    
    goal = f"""Analyze code across multiple programming languages for performance bottlenecks and optimization opportunities.
    
    SUPPORTED LANGUAGES: {', '.join(supported_languages)}
    
    For each language, focus on language-specific performance concerns:
    """
    
    performance_patterns = {
        'java': ['Memory leaks', 'GC tuning', 'Database queries', 'Threading'],
        'python': ['GIL issues', 'Memory usage', 'NumPy optimization', 'Async patterns'],
        'javascript': ['DOM optimization', 'Bundle size', 'Memory leaks', 'Async handling'],
        'typescript': ['Bundle optimization', 'Type checking', 'Tree shaking', 'Build performance'],
        'csharp': ['Memory management', 'LINQ optimization', 'Threading', 'GC tuning'],
        'cpp': ['Memory allocation', 'Cache optimization', 'Algorithm complexity', 'Compiler flags'],
        'go': ['Goroutine management', 'Memory patterns', 'GC tuning', 'Channel optimization'],
        'rust': ['Memory allocation', 'Ownership optimization', 'Async efficiency', 'Zero-cost abstractions']
    }
    
    for language in supported_languages:
        patterns = performance_patterns.get(language, ['General performance issues'])
        goal += f"""
    {language.upper()} PERFORMANCE:
    - {', '.join(patterns)}
    """
    
    goal += """
    CROSS-LANGUAGE PERFORMANCE CONCERNS:
    - API performance across languages
    - Data flow optimization
    - Caching strategies
    - Database optimization
    - I/O operation efficiency
    - Memory management consistency
    - Concurrency patterns
    - Resource utilization
    """
    
    backstory = f"""You are a senior performance architect with extensive experience across multiple programming languages.
    You have deep knowledge of performance optimization techniques for: {', '.join(supported_languages)}.
    You understand cross-language performance concerns and can identify performance issues that span multiple languages.
    You have experience with performance testing, profiling, and optimization across different technology stacks.
    You can provide comprehensive performance recommendations for multi-language projects.
    """
    
    return Agent(
        role="Multi-Language Performance Analysis Expert",
        goal=goal,
        backstory=backstory,
        verbose=True,
        allow_delegation=False,
        llm=llm,
        max_iter=3
    )
