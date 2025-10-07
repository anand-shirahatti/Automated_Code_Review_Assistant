"""
Automated Java Project Code Review Assistant - Main

This entrypoint runs a 4-step MAS pipeline using CrewAI for project-wide analysis:
T1: Project Style (Linter Agent)         - parallel
T2: Project Complexity (Complexity Agent) - parallel
T3: Project Documentation (Doc Agent)     - parallel
T4: Project Synthesis (Summary Agent)     - sequential (after T1-T3)

The implementation runs T1-T3 concurrently by creating one-task Crews
and executing them in separate threads. After collecting their outputs
we call the Summary Agent to synthesize a final project report
and write it to reports/PROJECT_CODE_REVIEW_REPORT.md.
"""
import os
import concurrent.futures

from crewai import Crew, Process
from tasks.analysis_tasks import (
    create_project_style_task,
    create_project_complexity_task,
    create_project_documentation_task,
    create_project_synthesis_task,
)
from agents.summary_agent import create_summary_agent
from config import OUTPUT_DIR, OPENAI_API_KEY


def create_output_directory() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)


def run_single_task_crew(task) -> str:
    """Run a single-task Crew and return its result as string."""
    crew = Crew(tasks=[task], process=Process.sequential, verbose=True)
    res = crew.kickoff()
    return str(res)


def run_project_analysis(project_path: str):
    """Run project-wide analysis on all Java files in the project directory."""
    from project_analyzer import JavaProjectAnalyzer
    
    print("🔍 Starting Project Analysis...")
    print("=" * 60)
    
    # Initialize project analyzer
    analyzer = JavaProjectAnalyzer(project_path)
    
    # Scan for Java files
    print("📁 Scanning for Java files...")
    java_files = analyzer.scan_java_files()
    
    if not java_files:
        print("❌ No Java files found in the project directory.")
        return
    
    print(f"✅ Found {len(java_files)} Java files")
    
    # Analyze project structure
    print("🏗️ Analyzing project structure...")
    structure = analyzer.analyze_project_structure()
    
    # Combine all Java code with file context
    print("📝 Combining project code...")
    combined_code = ""
    for file_path in java_files:
        content = analyzer.get_file_content(file_path)
        if content:
            combined_code += f"\n\n// ===== FILE: {file_path} =====\n{content}"
    
    print(f"📊 Total project size: {len(combined_code)} characters")
    print(f"📦 Packages: {', '.join(structure['packages'])}")
    print(f"🏛️ Classes: {len([c for c in structure['classes'] if c['type'] == 'class'])}")
    print(f"🔌 Interfaces: {len([c for c in structure['classes'] if c['type'] == 'interface'])}")
    print()
    
    # Run project analysis tasks
    print("🔄 Running project analysis tasks...")
    
    # Create project tasks
    t1 = create_project_style_task(combined_code, java_files, structure)
    t2 = create_project_complexity_task(combined_code, java_files, structure)
    t3 = create_project_documentation_task(combined_code, java_files, structure)
    t4 = create_project_synthesis_task()
    
    # Run T1-T3 in parallel
    results = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:
        futures = {
            ex.submit(run_single_task_crew, t1): 'style',
            ex.submit(run_single_task_crew, t2): 'complexity',
            ex.submit(run_single_task_crew, t3): 'documentation',
        }

        for fut in concurrent.futures.as_completed(futures):
            name = futures[fut]
            try:
                results[name] = fut.result()
                print(f"✅ {name} analysis complete")
            except Exception as e:
                results[name] = f"Error during {name} analysis: {e}"
                print(f"❌ {name} analysis failed: {e}")
    
    # Run synthesis (T4) with project context
    print("🧭 Running project synthesis...")
    summary_agent = create_summary_agent()
    
    desc = f"""
    Synthesize the findings from the project analysis agents into a single, prioritized
    PROJECT_CODE_REVIEW_REPORT.md formatted markdown string. The analysis outputs follow.

    PROJECT STRUCTURE:
    - Total Files: {structure['total_files']}
    - Packages: {', '.join(structure['packages'])}
    - Classes: {len([c for c in structure['classes'] if c['type'] == 'class'])}
    - Interfaces: {len([c for c in structure['classes'] if c['type'] == 'interface'])}

    STYLE ANALYSIS (T1):
    {results.get('style')}

    COMPLEXITY ANALYSIS (T2):
    {results.get('complexity')}

    DOCUMENTATION ANALYSIS (T3):
    {results.get('documentation')}
    """
    
    t4.description = desc
    crew = Crew(tasks=[t4], process=Process.sequential, verbose=True)
    
    try:
        final_report = crew.kickoff()
        final_text = final_report if isinstance(final_report, str) else str(final_report)
        
        # Save project report
        create_output_directory()
        out_path = os.path.join(OUTPUT_DIR, "PROJECT_CODE_REVIEW_REPORT.md")
        with open(out_path, 'w', encoding='utf-8') as f:
            f.write(final_text)
        print(f"📋 Project report saved to: {out_path}")
        print("✅ Project analysis completed successfully!")
        
    except Exception as e:
        print(f"❌ Error during project synthesis: {e}")


def main():
    print("☕ Automated Java Project Code Review Assistant")
    print("=" * 60)

    if not OPENAI_API_KEY:
        print("❌ OPENAI_API_KEY not found. Please set it in your environment or .env file.")
        return

    # Get project path
    project_path = input("Enter project directory path (press Enter to use 'examples'): ").strip()
    if not project_path:
        project_path = 'examples'
    
    if not os.path.exists(project_path):
        print(f"❌ Project directory not found: {project_path}")
        return
    
    # Run project analysis
    run_project_analysis(project_path)


if __name__ == '__main__':
    main()

