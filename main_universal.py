"""
Universal Automated Code Review Assistant - Main
Supports multiple programming languages and frameworks with automatic detection
"""
import os
import concurrent.futures
from typing import Dict, List, Optional, Any

from crewai import Crew, Process, Task
from multi_language_analyzer import MultiLanguageProjectAnalyzer
from language_detector import detect_project_languages
from agents.universal_linter_agent import create_universal_linter_agent, create_multi_language_linter_agent
from agents.universal_complexity_agent import create_universal_complexity_agent, create_multi_language_complexity_agent
from agents.universal_documentation_agent import create_universal_documentation_agent, create_multi_language_documentation_agent
from agents.security_agent import create_security_agent, create_multi_language_security_agent
from agents.performance_agent import create_performance_agent, create_multi_language_performance_agent
from agents.test_coverage_agent import create_test_coverage_agent, create_multi_language_test_coverage_agent
from agents.dependency_agent import create_dependency_agent, create_multi_language_dependency_agent
from agents.api_design_agent import create_api_design_agent, create_multi_language_api_design_agent
from agents.summary_agent import create_summary_agent
from config_universal import OUTPUT_DIR, OPENAI_API_KEY
from coding_standards import coding_standards
from enhanced_code_analyzer import enhanced_analyzer
from enhanced_analysis_integration import integrate_enhanced_analysis

def create_output_directory() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)

def get_standards_references_for_report(languages: List[str]) -> str:
    """Get specific applied standards for the report"""
    standards_info = []
    
    for language in languages:
        # Get specific rules that would be applied for this language
        rules = coding_standards.get_rules_for_language(language)
        
        if rules:
            standards_info.append(f"\n### {language.upper()} Standards Applied:")
            
            # Group by category
            categories = {}
            for rule in rules:
                if rule.category not in categories:
                    categories[rule.category] = []
                categories[rule.category].append(rule.name)
            
            for category, rule_names in categories.items():
                standards_info.append(f"- **{category.title()} Standards:**")
                for rule_name in rule_names:
                    standards_info.append(f"  - {rule_name}")
        else:
            standards_info.append(f"\n### {language.upper()} Standards Applied:")
            standards_info.append(f"- General {language} best practices and conventions")
    
    return "\n".join(standards_info) if standards_info else "General coding best practices and conventions"

def get_detected_principles_for_report(languages: List[str]) -> str:
    """Get detected principles for the report"""
    principles_info = []
    
    for language in languages:
        # Get specific principles that would be detected for this language
        principles = coding_standards.get_detected_principles(language)
        
        if principles:
            principles_info.append(f"\n### {language.upper()} Principles Detected:")
            
            for principle_name, descriptions in principles.items():
                principles_info.append(f"- **{principle_name}:**")
                for description in descriptions:
                    principles_info.append(f"  - {description}")
        else:
            principles_info.append(f"\n### {language.upper()} Principles Detected:")
            principles_info.append(f"- General {language} coding principles and best practices")
    
    return "\n".join(principles_info) if principles_info else "General coding principles and best practices"

def perform_enhanced_analysis(project_path: str, project_structure: Dict[str, Any]) -> Dict[str, Any]:
    """Perform enhanced code analysis with line numbers and specific recommendations"""
    print("🔍 Performing enhanced code analysis with line numbers...")
    
    analysis_results = []
    
    for language, files in project_structure.get('files_by_language', {}).items():
        print(f"📊 Analyzing {language.upper()} files with enhanced analyzer...")
        
        for file_path in files:
            try:
                analysis = enhanced_analyzer.analyze_file(file_path, language)
                if 'error' not in analysis:
                    analysis_results.append(analysis)
            except Exception as e:
                print(f"❌ Error analyzing {file_path}: {str(e)}")
    
    # Generate detailed report
    detailed_report = enhanced_analyzer.generate_detailed_report(analysis_results)
    
    return {
        "analysis_results": analysis_results,
        "detailed_report": detailed_report,
        "total_files_analyzed": len(analysis_results),
        "total_issues": sum(len(result.get('issues', [])) for result in analysis_results),
        "total_recommendations": sum(len(result.get('recommendations', [])) for result in analysis_results),
        "total_violations": sum(len(result.get('violations', [])) for result in analysis_results)
    }

def run_single_task_crew(task) -> str:
    """Run a single-task Crew and return its result as string."""
    crew = Crew(tasks=[task], process=Process.sequential, verbose=True)
    res = crew.kickoff()
    return str(res)

def create_universal_analysis_tasks(combined_code: str, project_structure: Dict, language: str, framework: Optional[str] = None):
    """
    Create analysis tasks for a specific language
    """
    
    # Create language-specific agents
    linter_agent = create_universal_linter_agent(language, framework)
    complexity_agent = create_universal_complexity_agent(language, framework)
    documentation_agent = create_universal_documentation_agent(language, framework)
    
    # Create tasks
    style_task = Task(
        description=f"""
        Analyze the following {language.upper()} code for style and convention violations:
        
        {combined_code}
        
        Focus on {language}-specific coding standards and best practices.
        """,
        agent=linter_agent,
        expected_output=f"""A detailed {language} style analysis report including:
        - List of all style violations found
        - Specific line numbers and code snippets
        - Severity level for each violation (Critical, Major, Minor)
        - Specific recommendations for fixing each issue
        - Overall style score (0-100)"""
    )
    
    complexity_task = Task(
        description=f"""
        Analyze the following {language.upper()} code for complexity and architectural issues:
        
        {combined_code}
        
        Focus on {language}-specific complexity metrics and architectural patterns.
        """,
        agent=complexity_agent,
        expected_output=f"""A comprehensive {language} complexity analysis report including:
        - Cyclomatic complexity scores for each method/function
        - Methods/functions exceeding complexity thresholds
        - Architectural issues and design problems
        - Refactoring recommendations with specific examples
        - Maintainability score (0-100)
        - Priority ranking of issues by impact"""
    )
    
    documentation_task = Task(
        description=f"""
        Analyze the following {language.upper()} code for documentation quality:
        
        {combined_code}
        
        Focus on {language}-specific documentation standards and conventions.
        """,
        agent=documentation_agent,
        expected_output=f"""A detailed {language} documentation analysis report including:
        - Documentation coverage percentage
        - List of missing documentation
        - Quality assessment of existing documentation
        - Specific recommendations for improvement
        - API contract clarity score (0-100)
        - Priority list of documentation gaps"""
    )
    
    return style_task, complexity_task, documentation_task

def create_comprehensive_analysis_tasks(combined_code: str, project_structure: Dict, language: str, framework: Optional[str] = None):
    """
    Create comprehensive analysis tasks with all agents for a specific language
    """
    
    # Create all language-specific agents
    linter_agent = create_universal_linter_agent(language, framework)
    complexity_agent = create_universal_complexity_agent(language, framework)
    documentation_agent = create_universal_documentation_agent(language, framework)
    security_agent = create_security_agent(language, framework)
    performance_agent = create_performance_agent(language, framework)
    test_coverage_agent = create_test_coverage_agent(language, framework)
    dependency_agent = create_dependency_agent(language, framework)
    api_design_agent = create_api_design_agent(language, framework)
    
    # Create all tasks
    tasks = []
    
    # Style Analysis Task
    tasks.append(Task(
        description=f"""
        Analyze the following {language.upper()} code for style and convention violations:
        
        {combined_code}
        
        Focus on {language}-specific coding standards and best practices.
        """,
        agent=linter_agent,
        expected_output=f"""A detailed {language} style analysis report including:
        - List of all style violations found
        - Specific line numbers and code snippets
        - Severity level for each violation (Critical, Major, Minor)
        - Specific recommendations for fixing each issue
        - Overall style score (0-100)"""
    ))
    
    # Complexity Analysis Task
    tasks.append(Task(
        description=f"""
        Analyze the following {language.upper()} code for complexity and architectural issues:
        
        {combined_code}
        
        Focus on {language}-specific complexity metrics and architectural patterns.
        """,
        agent=complexity_agent,
        expected_output=f"""A comprehensive {language} complexity analysis report including:
        - Cyclomatic complexity scores for each method/function
        - Methods/functions exceeding complexity thresholds
        - Architectural issues and design problems
        - Refactoring recommendations with specific examples
        - Maintainability score (0-100)
        - Priority ranking of issues by impact"""
    ))
    
    # Documentation Analysis Task
    tasks.append(Task(
        description=f"""
        Analyze the following {language.upper()} code for documentation quality:
        
        {combined_code}
        
        Focus on {language}-specific documentation standards and conventions.
        """,
        agent=documentation_agent,
        expected_output=f"""A detailed {language} documentation analysis report including:
        - Documentation coverage percentage
        - List of missing documentation
        - Quality assessment of existing documentation
        - Specific recommendations for improvement
        - API contract clarity score (0-100)
        - Priority list of documentation gaps"""
    ))
    
    # Security Analysis Task
    tasks.append(Task(
        description=f"""
        Analyze the following {language.upper()} code for security vulnerabilities and security best practices:
        
        {combined_code}
        
        Focus on {language}-specific security concerns and vulnerabilities.
        """,
        agent=security_agent,
        expected_output=f"""A comprehensive {language} security analysis report including:
        - Security vulnerabilities found
        - Security best practices assessment
        - OWASP Top 10 compliance
        - Security recommendations
        - Security score (0-100)
        - Priority ranking of security issues"""
    ))
    
    # Performance Analysis Task
    tasks.append(Task(
        description=f"""
        Analyze the following {language.upper()} code for performance bottlenecks and optimization opportunities:
        
        {combined_code}
        
        Focus on {language}-specific performance concerns and optimization opportunities.
        """,
        agent=performance_agent,
        expected_output=f"""A comprehensive {language} performance analysis report including:
        - Performance bottlenecks identified
        - Optimization opportunities
        - Performance recommendations
        - Performance score (0-100)
        - Priority ranking of performance issues"""
    ))
    
    # Test Coverage Analysis Task
    tasks.append(Task(
        description=f"""
        Analyze the following {language.upper()} code for test coverage and testing best practices:
        
        {combined_code}
        
        Focus on {language}-specific testing concerns and test quality.
        """,
        agent=test_coverage_agent,
        expected_output=f"""A comprehensive {language} test coverage analysis report including:
        - Test coverage percentage
        - Test quality assessment
        - Testing best practices
        - Test recommendations
        - Test coverage score (0-100)
        - Priority ranking of testing issues"""
    ))
    
    # Dependency Analysis Task
    tasks.append(Task(
        description=f"""
        Analyze the following {language.upper()} code for dependency management and package security:
        
        {combined_code}
        
        Focus on {language}-specific dependency concerns and package management.
        """,
        agent=dependency_agent,
        expected_output=f"""A comprehensive {language} dependency analysis report including:
        - Dependency management assessment
        - Security vulnerability scanning
        - Package optimization opportunities
        - Dependency recommendations
        - Dependency score (0-100)
        - Priority ranking of dependency issues"""
    ))
    
    # API Design Analysis Task
    tasks.append(Task(
        description=f"""
        Analyze the following {language.upper()} code for API design quality and interface consistency:
        
        {combined_code}
        
        Focus on {language}-specific API design concerns and best practices.
        """,
        agent=api_design_agent,
        expected_output=f"""A comprehensive {language} API design analysis report including:
        - API design quality assessment
        - Interface consistency analysis
        - API best practices
        - API recommendations
        - API design score (0-100)
        - Priority ranking of API issues"""
    ))
    
    return tasks

def create_multi_language_analysis_tasks(combined_code: str, project_structure: Dict):
    """
    Create analysis tasks for multi-language projects
    """
    
    # Create multi-language agents
    linter_agent = create_multi_language_linter_agent()
    complexity_agent = create_multi_language_complexity_agent()
    documentation_agent = create_multi_language_documentation_agent()
    
    # Get language breakdown
    languages = project_structure.get('languages', [])
    language_info = []
    for lang in languages:
        analysis = project_structure.get('language_analysis', {}).get(lang, {})
        file_count = analysis.get('file_count', 0)
        language_info.append(f"- {lang.upper()}: {file_count} files")
    
    style_task = Task(
        description=f"""
        Analyze the following multi-language code for style and convention violations:
        
        Languages detected: {', '.join(languages)}
        {chr(10).join(language_info)}
        
        Combined Code:
        {combined_code}
        
        Focus on language-specific coding standards and cross-language consistency.
        """,
        agent=linter_agent,
        expected_output="""A comprehensive multi-language style analysis report including:
        - List of all style violations found across all languages
        - Language-specific violations and recommendations
        - Cross-language consistency issues
        - Severity level for each violation (Critical, Major, Minor)
        - Specific recommendations for fixing each issue
        - Overall project style score (0-100)"""
    )
    
    complexity_task = Task(
        description=f"""
        Analyze the following multi-language code for complexity and architectural issues:
        
        Languages detected: {', '.join(languages)}
        {chr(10).join(language_info)}
        
        Combined Code:
        {combined_code}
        
        Focus on language-specific complexity metrics and overall project architecture.
        """,
        agent=complexity_agent,
        expected_output="""A comprehensive multi-language complexity analysis report including:
        - Language-specific complexity analysis
        - Cross-language architectural issues
        - Overall project architecture assessment
        - Refactoring recommendations for each language
        - Project maintainability score (0-100)
        - Priority ranking of issues by impact across languages"""
    )
    
    documentation_task = Task(
        description=f"""
        Analyze the following multi-language code for documentation quality:
        
        Languages detected: {', '.join(languages)}
        {chr(10).join(language_info)}
        
        Combined Code:
        {combined_code}
        
        Focus on language-specific documentation standards and project-wide documentation consistency.
        """,
        agent=documentation_agent,
        expected_output="""A comprehensive multi-language documentation analysis report including:
        - Language-specific documentation coverage
        - Cross-language documentation consistency
        - Project-level documentation assessment
        - Specific recommendations for each language
        - Overall project documentation score (0-100)
        - Priority list of documentation gaps across all languages"""
    )
    
    return style_task, complexity_task, documentation_task

def create_comprehensive_multi_language_analysis_tasks(combined_code: str, project_structure: Dict):
    """
    Create comprehensive analysis tasks with all agents for multi-language projects
    """
    
    # Create all multi-language agents
    linter_agent = create_multi_language_linter_agent()
    complexity_agent = create_multi_language_complexity_agent()
    documentation_agent = create_multi_language_documentation_agent()
    security_agent = create_multi_language_security_agent()
    performance_agent = create_multi_language_performance_agent()
    test_coverage_agent = create_multi_language_test_coverage_agent()
    dependency_agent = create_multi_language_dependency_agent()
    api_design_agent = create_multi_language_api_design_agent()
    
    # Get language breakdown
    languages = project_structure.get('languages', [])
    language_info = []
    for lang in languages:
        analysis = project_structure.get('language_analysis', {}).get(lang, {})
        file_count = analysis.get('file_count', 0)
        language_info.append(f"- {lang.upper()}: {file_count} files")
    
    # Create all tasks
    tasks = []
    
    # Style Analysis Task
    tasks.append(Task(
        description=f"""
        Analyze the following multi-language code for style and convention violations:
        
        Languages detected: {', '.join(languages)}
        {chr(10).join(language_info)}
        
        Combined Code:
        {combined_code}
        
        Focus on language-specific coding standards and cross-language consistency.
        """,
        agent=linter_agent,
        expected_output="""A comprehensive multi-language style analysis report including:
        - List of all style violations found across all languages
        - Language-specific violations and recommendations
        - Cross-language consistency issues
        - Severity level for each violation (Critical, Major, Minor)
        - Specific recommendations for fixing each issue
        - Overall project style score (0-100)"""
    ))
    
    # Complexity Analysis Task
    tasks.append(Task(
        description=f"""
        Analyze the following multi-language code for complexity and architectural issues:
        
        Languages detected: {', '.join(languages)}
        {chr(10).join(language_info)}
        
        Combined Code:
        {combined_code}
        
        Focus on language-specific complexity metrics and overall project architecture.
        """,
        agent=complexity_agent,
        expected_output="""A comprehensive multi-language complexity analysis report including:
        - Language-specific complexity analysis
        - Cross-language architectural issues
        - Overall project architecture assessment
        - Refactoring recommendations for each language
        - Project maintainability score (0-100)
        - Priority ranking of issues by impact across languages"""
    ))
    
    # Documentation Analysis Task
    tasks.append(Task(
        description=f"""
        Analyze the following multi-language code for documentation quality:
        
        Languages detected: {', '.join(languages)}
        {chr(10).join(language_info)}
        
        Combined Code:
        {combined_code}
        
        Focus on language-specific documentation standards and project-wide documentation consistency.
        """,
        agent=documentation_agent,
        expected_output="""A comprehensive multi-language documentation analysis report including:
        - Language-specific documentation coverage
        - Cross-language documentation consistency
        - Project-level documentation assessment
        - Specific recommendations for each language
        - Overall project documentation score (0-100)
        - Priority list of documentation gaps across all languages"""
    ))
    
    # Security Analysis Task
    tasks.append(Task(
        description=f"""
        Analyze the following multi-language code for security vulnerabilities and security best practices:
        
        Languages detected: {', '.join(languages)}
        {chr(10).join(language_info)}
        
        Combined Code:
        {combined_code}
        
        Focus on language-specific security concerns and cross-language security consistency.
        """,
        agent=security_agent,
        expected_output="""A comprehensive multi-language security analysis report including:
        - Language-specific security vulnerabilities
        - Cross-language security issues
        - Overall project security assessment
        - Security recommendations for each language
        - Overall project security score (0-100)
        - Priority ranking of security issues across languages"""
    ))
    
    # Performance Analysis Task
    tasks.append(Task(
        description=f"""
        Analyze the following multi-language code for performance bottlenecks and optimization opportunities:
        
        Languages detected: {', '.join(languages)}
        {chr(10).join(language_info)}
        
        Combined Code:
        {combined_code}
        
        Focus on language-specific performance concerns and cross-language performance optimization.
        """,
        agent=performance_agent,
        expected_output="""A comprehensive multi-language performance analysis report including:
        - Language-specific performance bottlenecks
        - Cross-language performance issues
        - Overall project performance assessment
        - Performance recommendations for each language
        - Overall project performance score (0-100)
        - Priority ranking of performance issues across languages"""
    ))
    
    # Test Coverage Analysis Task
    tasks.append(Task(
        description=f"""
        Analyze the following multi-language code for test coverage and testing best practices:
        
        Languages detected: {', '.join(languages)}
        {chr(10).join(language_info)}
        
        Combined Code:
        {combined_code}
        
        Focus on language-specific testing concerns and cross-language testing consistency.
        """,
        agent=test_coverage_agent,
        expected_output="""A comprehensive multi-language test coverage analysis report including:
        - Language-specific test coverage
        - Cross-language testing consistency
        - Overall project testing assessment
        - Testing recommendations for each language
        - Overall project testing score (0-100)
        - Priority ranking of testing issues across languages"""
    ))
    
    # Dependency Analysis Task
    tasks.append(Task(
        description=f"""
        Analyze the following multi-language code for dependency management and package security:
        
        Languages detected: {', '.join(languages)}
        {chr(10).join(language_info)}
        
        Combined Code:
        {combined_code}
        
        Focus on language-specific dependency concerns and cross-language dependency management.
        """,
        agent=dependency_agent,
        expected_output="""A comprehensive multi-language dependency analysis report including:
        - Language-specific dependency management
        - Cross-language dependency consistency
        - Overall project dependency assessment
        - Dependency recommendations for each language
        - Overall project dependency score (0-100)
        - Priority ranking of dependency issues across languages"""
    ))
    
    # API Design Analysis Task
    tasks.append(Task(
        description=f"""
        Analyze the following multi-language code for API design quality and interface consistency:
        
        Languages detected: {', '.join(languages)}
        {chr(10).join(language_info)}
        
        Combined Code:
        {combined_code}
        
        Focus on language-specific API design concerns and cross-language API consistency.
        """,
        agent=api_design_agent,
        expected_output="""A comprehensive multi-language API design analysis report including:
        - Language-specific API design quality
        - Cross-language API consistency
        - Overall project API assessment
        - API recommendations for each language
        - Overall project API score (0-100)
        - Priority ranking of API issues across languages"""
    ))
    
    return tasks

def run_language_analysis(project_path: str, language: str, framework: Optional[str] = None):
    """Run analysis for a specific language"""
    print(f"🔍 Starting {language.upper()} Analysis...")
    print("=" * 60)
    
    # Initialize analyzer
    analyzer = MultiLanguageProjectAnalyzer(project_path)
    project_structure = analyzer.analyze_project()
    
    if language not in project_structure.get('languages', []):
        print(f"❌ {language.upper()} not detected in project.")
        return
    
    # Get language-specific files and code
    language_files = analyzer.language_detector.get_language_files(language)
    combined_code = analyzer.get_combined_code(language)
    
    print(f"✅ Found {len(language_files)} {language.upper()} files")
    
    # Create analysis tasks
    style_task, complexity_task, documentation_task = create_universal_analysis_tasks(
        combined_code, project_structure, language, framework
    )
    
    # Run analysis tasks in parallel
    results = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:
        futures = {
            ex.submit(run_single_task_crew, style_task): 'style',
            ex.submit(run_single_task_crew, complexity_task): 'complexity',
            ex.submit(run_single_task_crew, documentation_task): 'documentation',
        }

        for fut in concurrent.futures.as_completed(futures):
            name = futures[fut]
            try:
                results[name] = fut.result()
                print(f"✅ {language.upper()} {name} analysis complete")
            except Exception as e:
                results[name] = f"Error during {name} analysis: {e}"
                print(f"❌ {language.upper()} {name} analysis failed: {e}")
    
    # Create synthesis task
    summary_agent = create_summary_agent()
    synthesis_task = Task(
        description=f"""
        Synthesize the findings from the {language.upper()} analysis agents into a single, prioritized
        {language.upper()}_CODE_REVIEW_REPORT.md formatted markdown string.
        
        STYLE ANALYSIS:
        {results.get('style')}
        
        COMPLEXITY ANALYSIS:
        {results.get('complexity')}
        
        DOCUMENTATION ANALYSIS:
        {results.get('documentation')}
        """,
        agent=summary_agent,
        expected_output=f"""A comprehensive {language.upper()}_CODE_REVIEW_REPORT.md file containing:
        - Executive Summary with overall {language} code quality score
        - Critical Issues (must fix immediately)
        - Major Issues (should fix soon)
        - Minor Issues (nice to have improvements)
        - Detailed findings from each analysis area
        - Specific recommendations with code examples
        - Priority action items for the developer
        - Professional formatting suitable for team review"""
    )
    
    # Run synthesis
    print(f"🧭 Running {language.upper()} synthesis...")
    crew = Crew(tasks=[synthesis_task], process=Process.sequential, verbose=True)
    
    try:
        final_report = crew.kickoff()
        final_text = final_report if isinstance(final_report, str) else str(final_report)
        
        # Save language-specific report
        create_output_directory()
        out_path = os.path.join(OUTPUT_DIR, f"{language.upper()}_CODE_REVIEW_REPORT.md")
        with open(out_path, 'w', encoding='utf-8') as f:
            f.write(final_text)
        print(f"📋 {language.upper()} report saved to: {out_path}")
        print(f"✅ {language.upper()} analysis completed successfully!")
        
    except Exception as e:
        print(f"❌ Error during {language.upper()} synthesis: {e}")

def run_multi_language_analysis(project_path: str):
    """Run analysis for all detected languages"""
    print("🔍 Starting Multi-Language Project Analysis...")
    print("=" * 60)
    
    # Initialize analyzer
    analyzer = MultiLanguageProjectAnalyzer(project_path)
    project_structure = analyzer.analyze_project()
    
    if not project_structure.get('languages'):
        print("❌ No programming languages detected in the project.")
        return
    
    print(f"✅ Detected {len(project_structure['languages'])} programming languages")
    
    # Get combined code for all languages
    combined_code = analyzer.get_combined_code()
    
    # Perform enhanced analysis with line numbers
    enhanced_analysis = perform_enhanced_analysis(project_path, project_structure)
    print(f"🔍 Enhanced analysis complete: {enhanced_analysis['total_issues']} issues, {enhanced_analysis['total_recommendations']} recommendations found")
    
    # Create multi-language analysis tasks
    style_task, complexity_task, documentation_task = create_multi_language_analysis_tasks(
        combined_code, project_structure
    )
    
    # Run analysis tasks in parallel
    results = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:
        futures = {
            ex.submit(run_single_task_crew, style_task): 'style',
            ex.submit(run_single_task_crew, complexity_task): 'complexity',
            ex.submit(run_single_task_crew, documentation_task): 'documentation',
        }

        for fut in concurrent.futures.as_completed(futures):
            name = futures[fut]
            try:
                results[name] = fut.result()
                print(f"✅ {name} analysis complete")
            except Exception as e:
                results[name] = f"Error during {name} analysis: {e}"
                print(f"❌ {name} analysis failed: {e}")
    
    # Get enhanced analysis results
    enhanced_analysis_section = integrate_enhanced_analysis(project_structure, results)
    
    # Create synthesis task
    summary_agent = create_summary_agent()
    synthesis_task = Task(
        description=f"""
        Synthesize the findings from the multi-language analysis agents into a single, prioritized
        MULTI_LANGUAGE_CODE_REVIEW_REPORT.md formatted markdown string.
        
        PROJECT STRUCTURE:
        - Languages: {', '.join(project_structure['languages'])}
        - Total Files: {project_structure['total_files']}
        - Primary Language: {project_structure['primary_language']}
        
        APPLIED STANDARDS:
        {get_standards_references_for_report(project_structure['languages'])}
        
        DETECTED PRINCIPLES:
        {get_detected_principles_for_report(project_structure['languages'])}
        
        STYLE ANALYSIS:
        {results.get('style')}
        
        COMPLEXITY ANALYSIS:
        {results.get('complexity')}
        
        DOCUMENTATION ANALYSIS:
        {results.get('documentation')}
        """,
        agent=summary_agent,
        expected_output="""A comprehensive MULTI_LANGUAGE_CODE_REVIEW_REPORT.md file containing:
        - Executive Summary with overall project code quality score
        - Applied Standards section showing exactly which standards were checked during analysis
        - Detected Principles section showing which coding principles the project is using
        - Language-specific analysis sections
        - Critical Issues (must fix immediately) across all languages
        - Major Issues (should fix soon) across all languages
        - Minor Issues (nice to have improvements) across all languages
        - Detailed findings from each analysis area across all languages
        - Specific recommendations with code examples for each language
        - Priority action items for the development team
        - Cross-language consistency recommendations
        - Standards references with URLs where applicable
        - Professional formatting suitable for team review"""
    )
    
    # Run synthesis
    print("🧭 Running multi-language synthesis...")
    crew = Crew(tasks=[synthesis_task], process=Process.sequential, verbose=True)
    
    try:
        final_report = crew.kickoff()
        final_text = final_report if isinstance(final_report, str) else str(final_report)
        
        # Save multi-language report
        create_output_directory()
        out_path = os.path.join(OUTPUT_DIR, "MULTI_LANGUAGE_CODE_REVIEW_REPORT.md")
        with open(out_path, 'w', encoding='utf-8') as f:
            f.write(final_text)
        print(f"📋 Multi-language report saved to: {out_path}")
        print("✅ Multi-language analysis completed successfully!")
        
    except Exception as e:
        print(f"❌ Error during multi-language synthesis: {e}")

def run_comprehensive_language_analysis(project_path: str, language: str, framework: Optional[str] = None):
    """Run comprehensive analysis for a specific language with all agents"""
    print(f"🔍 Starting Comprehensive {language.upper()} Analysis...")
    print("=" * 60)
    print("🚀 Running 8 specialized agents in parallel for maximum speed!")
    
    # Initialize analyzer
    analyzer = MultiLanguageProjectAnalyzer(project_path)
    project_structure = analyzer.analyze_project()
    
    if language not in project_structure.get('languages', []):
        print(f"❌ {language.upper()} not detected in project.")
        return
    
    # Get language-specific files and code
    language_files = analyzer.language_detector.get_language_files(language)
    combined_code = analyzer.get_combined_code(language)
    
    print(f"✅ Found {len(language_files)} {language.upper()} files")
    
    # Create comprehensive analysis tasks
    tasks = create_comprehensive_analysis_tasks(combined_code, project_structure, language, framework)
    
    # Run all 8 agents in parallel for maximum speed
    results = {}
    agent_names = ['style', 'complexity', 'documentation', 'security', 'performance', 'testing', 'dependency', 'api']
    
    print("🔄 Running all 8 agents in parallel...")
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
        futures = {
            ex.submit(run_single_task_crew, task): name 
            for task, name in zip(tasks, agent_names)
        }

        for fut in concurrent.futures.as_completed(futures):
            name = futures[fut]
            try:
                results[name] = fut.result()
                print(f"✅ {language.upper()} {name} analysis complete")
            except Exception as e:
                results[name] = f"Error during {name} analysis: {e}"
                print(f"❌ {language.upper()} {name} analysis failed: {e}")
    
    # Create comprehensive synthesis task
    summary_agent = create_summary_agent()
    synthesis_task = Task(
        description=f"""
        Synthesize the findings from all 8 {language.upper()} analysis agents into a single, prioritized
        COMPREHENSIVE_{language.upper()}_CODE_REVIEW_REPORT.md formatted markdown string.
        
        APPLIED STANDARDS:
        {get_standards_references_for_report([language])}
        
        STYLE ANALYSIS:
        {results.get('style')}
        
        COMPLEXITY ANALYSIS:
        {results.get('complexity')}
        
        DOCUMENTATION ANALYSIS:
        {results.get('documentation')}
        
        SECURITY ANALYSIS:
        {results.get('security')}
        
        PERFORMANCE ANALYSIS:
        {results.get('performance')}
        
        TESTING ANALYSIS:
        {results.get('testing')}
        
        DEPENDENCY ANALYSIS:
        {results.get('dependency')}
        
        API DESIGN ANALYSIS:
        {results.get('api')}
        """,
        agent=summary_agent,
        expected_output=f"""A comprehensive COMPREHENSIVE_{language.upper()}_CODE_REVIEW_REPORT.md file containing:
        - Executive Summary with overall {language} code quality score
        - Applied Standards section showing exactly which standards were checked during analysis
        - Detected Principles section showing which coding principles the project is using
        - Critical Issues (must fix immediately) across all 8 areas
        - Major Issues (should fix soon) across all 8 areas
        - Minor Issues (nice to have improvements) across all 8 areas
        - Detailed findings from each of the 8 analysis areas
        - Specific recommendations with code examples for each area
        - Priority action items for the developer
        - Standards references with URLs where applicable
        - Professional formatting suitable for team review"""
    )
    
    # Run synthesis
    print(f"🧭 Running comprehensive {language.upper()} synthesis...")
    crew = Crew(tasks=[synthesis_task], process=Process.sequential, verbose=True)
    
    try:
        final_report = crew.kickoff()
        final_text = final_report if isinstance(final_report, str) else str(final_report)
        
        # Save comprehensive report
        create_output_directory()
        out_path = os.path.join(OUTPUT_DIR, f"COMPREHENSIVE_{language.upper()}_CODE_REVIEW_REPORT.md")
        with open(out_path, 'w', encoding='utf-8') as f:
            f.write(final_text)
        print(f"📋 Comprehensive {language.upper()} report saved to: {out_path}")
        print(f"✅ Comprehensive {language.upper()} analysis completed successfully!")
        
    except Exception as e:
        print(f"❌ Error during comprehensive {language.upper()} synthesis: {e}")

def run_comprehensive_multi_language_analysis(project_path: str):
    """Run comprehensive analysis for all detected languages with all agents"""
    print("🔍 Starting Comprehensive Multi-Language Analysis...")
    print("=" * 60)
    print("🚀 Running 8 specialized agents in parallel for maximum speed!")
    
    # Initialize analyzer
    analyzer = MultiLanguageProjectAnalyzer(project_path)
    project_structure = analyzer.analyze_project()
    
    if not project_structure.get('languages'):
        print("❌ No programming languages detected in the project.")
        return
    
    print(f"✅ Detected {len(project_structure['languages'])} programming languages")
    
    # Get combined code for all languages
    combined_code = analyzer.get_combined_code()
    
    # Create comprehensive multi-language analysis tasks
    tasks = create_comprehensive_multi_language_analysis_tasks(combined_code, project_structure)
    
    # Run all 8 agents in parallel for maximum speed
    results = {}
    agent_names = ['style', 'complexity', 'documentation', 'security', 'performance', 'testing', 'dependency', 'api']
    
    print("🔄 Running all 8 agents in parallel...")
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
        futures = {
            ex.submit(run_single_task_crew, task): name 
            for task, name in zip(tasks, agent_names)
        }

        for fut in concurrent.futures.as_completed(futures):
            name = futures[fut]
            try:
                results[name] = fut.result()
                print(f"✅ {name} analysis complete")
            except Exception as e:
                results[name] = f"Error during {name} analysis: {e}"
                print(f"❌ {name} analysis failed: {e}")
    
    # Create comprehensive synthesis task
    summary_agent = create_summary_agent()
    synthesis_task = Task(
        description=f"""
        Synthesize the findings from all 8 multi-language analysis agents into a single, prioritized
        COMPREHENSIVE_MULTI_LANGUAGE_CODE_REVIEW_REPORT.md formatted markdown string.
        
        PROJECT STRUCTURE:
        - Languages: {', '.join(project_structure['languages'])}
        - Total Files: {project_structure['total_files']}
        - Primary Language: {project_structure['primary_language']}
        
        APPLIED STANDARDS:
        {get_standards_references_for_report(project_structure['languages'])}
        
        DETECTED PRINCIPLES:
        {get_detected_principles_for_report(project_structure['languages'])}
        
        STYLE ANALYSIS:
        {results.get('style')}
        
        COMPLEXITY ANALYSIS:
        {results.get('complexity')}
        
        DOCUMENTATION ANALYSIS:
        {results.get('documentation')}
        
        SECURITY ANALYSIS:
        {results.get('security')}
        
        PERFORMANCE ANALYSIS:
        {results.get('performance')}
        
        TESTING ANALYSIS:
        {results.get('testing')}
        
        DEPENDENCY ANALYSIS:
        {results.get('dependency')}
        
        API DESIGN ANALYSIS:
        {results.get('api')}
        """,
        agent=summary_agent,
        expected_output="""A comprehensive COMPREHENSIVE_MULTI_LANGUAGE_CODE_REVIEW_REPORT.md file containing:
        - Executive Summary with overall project code quality score
        - Applied Standards section showing exactly which standards were checked during analysis
        - Detected Principles section showing which coding principles the project is using
        - Language-specific analysis sections for each of the 8 areas
        - Critical Issues (must fix immediately) across all languages and areas
        - Major Issues (should fix soon) across all languages and areas
        - Minor Issues (nice to have improvements) across all languages and areas
        - Detailed findings from each of the 8 analysis areas across all languages
        - Specific recommendations with code examples for each language and area
        - Priority action items for the development team
        - Cross-language consistency recommendations
        - Standards references with URLs where applicable
        - Professional formatting suitable for team review"""
    )
    
    # Run synthesis
    print("🧭 Running comprehensive multi-language synthesis...")
    crew = Crew(tasks=[synthesis_task], process=Process.sequential, verbose=True)
    
    try:
        final_report = crew.kickoff()
        final_text = final_report if isinstance(final_report, str) else str(final_report)
        
        # Save comprehensive report
        create_output_directory()
        out_path = os.path.join(OUTPUT_DIR, "COMPREHENSIVE_MULTI_LANGUAGE_CODE_REVIEW_REPORT.md")
        with open(out_path, 'w', encoding='utf-8') as f:
            f.write(final_text)
        print(f"📋 Comprehensive multi-language report saved to: {out_path}")
        print("✅ Comprehensive multi-language analysis completed successfully!")
        
    except Exception as e:
        print(f"❌ Error during comprehensive multi-language synthesis: {e}")

def main():
    print("🌍 Universal Automated Code Review Assistant")
    print("=" * 60)
    print("Supports: Java, Python, JavaScript, TypeScript, C#, C++, Go, Rust, and more!")
    print("=" * 60)

    if not OPENAI_API_KEY:
        print("❌ OPENAI_API_KEY not found. Please set it in your environment or .env file.")
        print("💡 Get your API key from: https://platform.openai.com/api-keys")
        return

    # Get project path
    project_path = input("Enter project directory path (press Enter to use 'examples'): ").strip()
    if not project_path:
        project_path = 'examples'
    
    if not os.path.exists(project_path):
        print(f"❌ Project directory not found: {project_path}")
        return
    
    # Detect languages in the project
    print("\n🔍 Detecting programming languages...")
    detector = detect_project_languages(project_path)
    detected_languages = detector.detected_languages
    
    if not detected_languages:
        print("❌ No programming languages detected in the project.")
        return
    
    print(f"\n✅ Detected {len(detected_languages)} programming languages:")
    for language, info in detected_languages.items():
        print(f"  - {language.upper()}: {info['count']} files")
        if info['frameworks']:
            print(f"    Frameworks: {', '.join(info['frameworks'])}")
        if info['tools']:
            print(f"    Tools: {', '.join(info['tools'])}")
    
    # Ask user for analysis type
    print("\n📋 Analysis Options:")
    print("1. Analyze all detected languages (Multi-language analysis)")
    print("2. Analyze specific language")
    print("3. Comprehensive analysis (All agents) - Multi-language")
    print("4. Comprehensive analysis (All agents) - Single language")
    print("5. Show supported languages and frameworks")
    
    choice = input("\nEnter your choice (1-5): ").strip()
    
    if choice == "1":
        # Multi-language analysis
        run_multi_language_analysis(project_path)
    
    elif choice == "2":
        # Single language analysis
        print(f"\nAvailable languages: {', '.join(detected_languages.keys())}")
        language = input("Enter language to analyze: ").strip().lower()
        
        if language not in detected_languages:
            print(f"❌ {language.upper()} not detected in project.")
            return
        
        # Check for frameworks
        frameworks = detected_languages[language]['frameworks']
        framework = None
        if frameworks:
            print(f"Detected frameworks: {', '.join(frameworks)}")
            framework_choice = input("Enter framework (or press Enter to skip): ").strip()
            if framework_choice in frameworks:
                framework = framework_choice
        
        run_language_analysis(project_path, language, framework)
    
    elif choice == "3":
        # Comprehensive multi-language analysis
        run_comprehensive_multi_language_analysis(project_path)
    
    elif choice == "4":
        # Comprehensive single language analysis
        print(f"\nAvailable languages: {', '.join(detected_languages.keys())}")
        language = input("Enter language to analyze: ").strip().lower()
        
        if language not in detected_languages:
            print(f"❌ {language.upper()} not detected in project.")
            return
        
        # Check for frameworks
        frameworks = detected_languages[language]['frameworks']
        framework = None
        if frameworks:
            print(f"Detected frameworks: {', '.join(frameworks)}")
            framework_choice = input("Enter framework (or press Enter to skip): ").strip()
            if framework_choice in frameworks:
                framework = framework_choice
        
        run_comprehensive_language_analysis(project_path, language, framework)
    
    elif choice == "5":
        # Show supported languages and frameworks
        print("\n🌍 Supported Languages and Frameworks:")
        print("=" * 50)
        
        supported_languages = coding_standards.get_supported_languages()
        for language in supported_languages:
            print(f"\n{language.upper()}:")
            frameworks = coding_standards.get_supported_frameworks(language)
            if frameworks:
                print(f"  Frameworks: {', '.join(frameworks)}")
            else:
                print("  Frameworks: None")
        
        print(f"\nTotal supported languages: {len(supported_languages)}")
    
    else:
        print("❌ Invalid choice. Please run the program again.")

if __name__ == '__main__':
    main()
