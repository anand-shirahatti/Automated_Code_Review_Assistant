"""
Analysis Tasks for the Automated Java Code Review Assistant
Implements tasks for both single file and project analysis
"""
from crewai import Task
from agents.linter_agent import create_linter_agent
from agents.complexity_agent import create_complexity_agent
from agents.documentation_agent import create_documentation_agent
from agents.summary_agent import create_summary_agent
from typing import List, Dict

def create_style_check_task(java_code: str):
    """
    Task T1: Run Style Check (Parallel)
    Analyzes Java file for cosmetic and style guideline violations
    """
    linter_agent = create_linter_agent()
    
    return Task(
        description=f"""
        Analyze the following Java code for style and convention violations:
        
        {java_code}
        
        Focus on:
        - Naming conventions (camelCase for variables/methods, PascalCase for classes)
        - Proper indentation and formatting
        - Unused imports
        - Final variable usage where appropriate
        - Brace style consistency
        - Blank line placement
        - Code organization and structure
        
        Provide specific line numbers and detailed explanations for each violation found.
        """,
        agent=linter_agent,
        expected_output="""A detailed style analysis report including:
        - List of all style violations found
        - Specific line numbers and code snippets
        - Severity level for each violation (Critical, Major, Minor)
        - Specific recommendations for fixing each issue
        - Overall style score (0-100)"""
    )

def create_complexity_analysis_task(java_code: str):
    """
    Task T2: Evaluate Logic Complexity (Parallel)
    Assesses method logic for architectural defects and complexity risks
    """
    complexity_agent = create_complexity_agent()
    
    return Task(
        description=f"""
        Analyze the following Java code for complexity and architectural issues:
        
        {java_code}
        
        Focus on:
        - Cyclomatic complexity of each method
        - Method length and single responsibility principle
        - Nesting depth and control flow complexity
        - Code duplication and maintainability
        - Architectural patterns and design issues
        - Testability concerns
        
        Calculate complexity metrics and identify methods that need refactoring.
        """,
        agent=complexity_agent,
        expected_output="""A comprehensive complexity analysis report including:
        - Cyclomatic complexity scores for each method
        - Methods exceeding complexity thresholds
        - Architectural issues and design problems
        - Refactoring recommendations with specific examples
        - Maintainability score (0-100)
        - Priority ranking of issues by impact"""
    )

def create_documentation_validation_task(java_code: str):
    """
    Task T3: Validate API Docs (Parallel)
    Ensures Javadoc coverage and correctness on all public interface points
    """
    documentation_agent = create_documentation_agent()
    
    return Task(
        description=f"""
        Analyze the following Java code for Javadoc documentation quality:
        
        {java_code}
        
        Focus on:
        - Javadoc presence for all public classes and methods
        - Completeness of @param and @return tags
        - Quality and clarity of descriptions
        - API contract documentation
        - Missing documentation for public interfaces
        - Inconsistent or poor documentation quality
        
        Calculate documentation coverage percentage and identify gaps.
        """,
        agent=documentation_agent,
        expected_output="""A detailed documentation analysis report including:
        - Documentation coverage percentage
        - List of missing Javadoc comments
        - Quality assessment of existing documentation
        - Specific recommendations for improvement
        - API contract clarity score (0-100)
        - Priority list of documentation gaps"""
    )

def create_final_synthesis_task():
    """
    Task T4: Final Review Synthesis (Sequential)
    Compiles reports from T1, T2, and T3, prioritizes findings, and formats final output
    """
    summary_agent = create_summary_agent()
    
    return Task(
        description="""
        Synthesize the findings from all three analysis tasks into a comprehensive,
        prioritized code review report. Structure the report professionally with
        clear sections, severity levels, and actionable recommendations.
        
        Use the outputs from:
        - Style Check Analysis (T1)
        - Complexity Analysis (T2) 
        - Documentation Analysis (T3)
        
        Create a final report that prioritizes issues by impact and provides
        clear, actionable guidance for code improvement.
        """,
        agent=summary_agent,
        expected_output="""A comprehensive CODE_REVIEW_REPORT.md file containing:
        - Executive Summary with overall code quality score
        - Critical Issues (must fix immediately)
        - Major Issues (should fix soon)
        - Minor Issues (nice to have improvements)
        - Detailed findings from each analysis area
        - Specific recommendations with code examples
        - Priority action items for the developer
        - Professional formatting suitable for team review"""
    )

# ===== PROJECT ANALYSIS TASKS =====

def create_project_style_task(combined_code: str, java_files: List[str], structure: Dict):
    """
    Create enhanced style check task for project analysis
    """
    linter_agent = create_linter_agent()
    
    return Task(
        description=f"""
        Analyze the following Java project for style and convention violations across all files:
        
        Project Structure:
        - Total Files: {structure['total_files']}
        - Packages: {', '.join(structure['packages'])}
        - Classes: {len([c for c in structure['classes'] if c['type'] == 'class'])}
        - Interfaces: {len([c for c in structure['classes'] if c['type'] == 'interface'])}
        
        Files to analyze:
        {chr(10).join(f"- {file}" for file in java_files)}
        
        Combined Code:
        {combined_code}
        
        Focus on:
        - Naming conventions consistency across all files
        - Package structure and organization
        - Import statement organization
        - Code formatting consistency
        - File organization and structure
        - Cross-file naming consistency
        
        Provide specific file names, line numbers, and detailed explanations for each violation found.
        """,
        agent=linter_agent,
        expected_output="""A comprehensive project style analysis report including:
        - List of all style violations found across all files
        - Specific file names, line numbers and code snippets
        - Severity level for each violation (Critical, Major, Minor)
        - Cross-file consistency issues
        - Package organization problems
        - Specific recommendations for fixing each issue
        - Overall project style score (0-100)"""
    )

def create_project_complexity_task(combined_code: str, java_files: List[str], structure: Dict):
    """
    Create enhanced complexity analysis task for project analysis
    """
    complexity_agent = create_complexity_agent()
    
    return Task(
        description=f"""
        Analyze the following Java project for complexity and architectural issues across all files:
        
        Project Structure:
        - Total Files: {structure['total_files']}
        - Packages: {', '.join(structure['packages'])}
        - Classes: {len([c for c in structure['classes'] if c['type'] == 'class'])}
        - Interfaces: {len([c for c in structure['classes'] if c['type'] == 'interface'])}
        
        Files to analyze:
        {chr(10).join(f"- {file}" for file in java_files)}
        
        Combined Code:
        {combined_code}
        
        Focus on:
        - Overall project architecture and design patterns
        - Cyclomatic complexity across all methods
        - Class coupling and cohesion
        - Package dependencies and relationships
        - Code duplication across files
        - Maintainability and testability
        - Design pattern usage and consistency
        
        Calculate complexity metrics for the entire project and identify architectural issues.
        """,
        agent=complexity_agent,
        expected_output="""A comprehensive project complexity analysis report including:
        - Overall project architecture assessment
        - Cyclomatic complexity scores for all methods
        - Class coupling and cohesion analysis
        - Package dependency analysis
        - Code duplication analysis across files
        - Architectural issues and design problems
        - Refactoring recommendations for the entire project
        - Project maintainability score (0-100)
        - Priority ranking of issues by impact across the project"""
    )

def create_project_documentation_task(combined_code: str, java_files: List[str], structure: Dict):
    """
    Create enhanced documentation validation task for project analysis
    """
    documentation_agent = create_documentation_agent()
    
    return Task(
        description=f"""
        Analyze the following Java project for Javadoc documentation quality across all files:
        
        Project Structure:
        - Total Files: {structure['total_files']}
        - Packages: {', '.join(structure['packages'])}
        - Classes: {len([c for c in structure['classes'] if c['type'] == 'class'])}
        - Interfaces: {len([c for c in structure['classes'] if c['type'] == 'interface'])}
        
        Files to analyze:
        {chr(10).join(f"- {file}" for file in java_files)}
        
        Combined Code:
        {combined_code}
        
        Focus on:
        - Javadoc coverage across all public classes and methods
        - API documentation consistency across packages
        - Package-level documentation
        - Cross-file documentation consistency
        - Public interface documentation
        - Documentation quality and clarity
        
        Calculate documentation coverage percentage for the entire project.
        """,
        agent=documentation_agent,
        expected_output="""A comprehensive project documentation analysis report including:
        - Overall project documentation coverage percentage
        - List of missing Javadoc comments across all files
        - Package-level documentation gaps
        - API contract documentation analysis
        - Cross-file documentation consistency issues
        - Quality assessment of existing documentation
        - Specific recommendations for improvement across the project
        - Project API contract clarity score (0-100)
        - Priority list of documentation gaps across all files"""
    )

def create_project_synthesis_task():
    """
    Create enhanced synthesis task for project analysis
    """
    summary_agent = create_summary_agent()
    
    return Task(
        description="""
        Synthesize the findings from all three project analysis tasks into a comprehensive,
        prioritized project code review report. Structure the report professionally with
        clear sections, severity levels, and actionable recommendations for the entire project.
        
        Use the outputs from:
        - Project Style Check Analysis
        - Project Complexity Analysis 
        - Project Documentation Analysis
        
        Create a final project report that prioritizes issues by impact across the entire
        project and provides clear, actionable guidance for project-wide code improvement.
        """,
        agent=summary_agent,
        expected_output="""A comprehensive PROJECT_CODE_REVIEW_REPORT.md file containing:
        - Executive Summary with overall project code quality score
        - Project Architecture Overview
        - Critical Issues (must fix immediately) across all files
        - Major Issues (should fix soon) across all files
        - Minor Issues (nice to have improvements) across all files
        - Detailed findings from each analysis area across the project
        - Specific recommendations with code examples for the entire project
        - Priority action items for the development team
        - Project-wide refactoring recommendations
        - Professional formatting suitable for team review"""
    )

