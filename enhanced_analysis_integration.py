"""
Enhanced Analysis Integration
Integrates the enhanced code analyzer with the existing code review system
"""
from enhanced_code_analyzer import enhanced_analyzer
from typing import Dict, List, Any

def integrate_enhanced_analysis(project_structure: Dict[str, Any], results: Dict[str, str]) -> str:
    """
    Integrate enhanced analysis results into the existing report format
    """
    enhanced_analysis = perform_enhanced_analysis_integration(project_structure)
    
    # Generate specific recommendations with line numbers in the format that matches the existing report
    specific_recommendations = generate_specific_recommendations_with_line_numbers(enhanced_analysis['analysis_results'])
    
    enhanced_section = f"""
## Specific Recommendations with Code Examples and Line Numbers

{specific_recommendations}

## Enhanced Analysis Summary
- **Total Files Analyzed**: {enhanced_analysis['total_files_analyzed']}
- **Total Issues Found**: {enhanced_analysis['total_issues']}
- **Total Recommendations**: {enhanced_analysis['total_recommendations']}
- **Total Violations**: {enhanced_analysis['total_violations']}

### Critical Issues with Line Numbers
{enhanced_analysis['critical_issues_summary']}

### Standards Violations with Line Numbers
{enhanced_analysis['violations_summary']}
"""
    
    return enhanced_section

def perform_enhanced_analysis_integration(project_structure: Dict[str, Any]) -> Dict[str, Any]:
    """
    Perform enhanced analysis and return formatted results
    """
    analysis_results = []
    
    for language, files in project_structure.get('files_by_language', {}).items():
        for file_path in files:
            try:
                analysis = enhanced_analyzer.analyze_file(file_path, language)
                if 'error' not in analysis:
                    analysis_results.append(analysis)
            except Exception as e:
                print(f"❌ Error analyzing {file_path}: {str(e)}")
    
    # Generate summaries
    total_issues = sum(len(result.get('issues', [])) for result in analysis_results)
    total_recommendations = sum(len(result.get('recommendations', [])) for result in analysis_results)
    total_violations = sum(len(result.get('violations', [])) for result in analysis_results)
    
    # Generate detailed report
    detailed_report = enhanced_analyzer.generate_detailed_report(analysis_results)
    
    # Generate specific summaries
    recommendations_summary = generate_recommendations_summary(analysis_results)
    critical_issues_summary = generate_critical_issues_summary(analysis_results)
    violations_summary = generate_violations_summary(analysis_results)
    
    return {
        "analysis_results": analysis_results,
        "detailed_report": detailed_report,
        "total_files_analyzed": len(analysis_results),
        "total_issues": total_issues,
        "total_recommendations": total_recommendations,
        "total_violations": total_violations,
        "recommendations_summary": recommendations_summary,
        "critical_issues_summary": critical_issues_summary,
        "violations_summary": violations_summary
    }

def generate_recommendations_summary(analysis_results: List[Dict[str, Any]]) -> str:
    """Generate a summary of all recommendations"""
    summary = ""
    
    for result in analysis_results:
        if result.get('recommendations'):
            summary += f"\n### 📁 {result['file_path']}\n\n"
            
            for rec in result['recommendations']:
                summary += f"**Line {rec['line_number']}**: {rec['explanation']}\n"
                summary += f"- **Impact**: {rec['impact']}\n"
                summary += f"- **Current Code**:\n```\n{rec['current_code']}\n```\n"
                summary += f"- **Suggested Code**:\n```\n{rec['suggested_code']}\n```\n\n"
    
    return summary if summary else "No specific recommendations generated."

def generate_critical_issues_summary(analysis_results: List[Dict[str, Any]]) -> str:
    """Generate a summary of critical issues"""
    summary = ""
    
    for result in analysis_results:
        critical_issues = [issue for issue in result.get('issues', []) if issue.get('severity') == 'high']
        
        if critical_issues:
            summary += f"\n### 📁 {result['file_path']}\n\n"
            
            for issue in critical_issues:
                summary += f"**Line {issue['line_number']}**: {issue['message']}\n"
                summary += f"- **Severity**: {issue['severity'].upper()}\n"
                summary += f"- **Rule**: {issue['rule_name']}\n"
                if issue.get('principle_violated'):
                    summary += f"- **Principle Violated**: {issue['principle_violated']}\n"
                summary += f"- **Current Code**:\n```\n{issue['code_snippet']}\n```\n"
                summary += f"- **Fix**: {issue['recommendation']}\n"
                summary += f"- **Corrected Code**:\n```\n{issue['after_code']}\n```\n\n"
    
    return summary if summary else "No critical issues found."

def generate_violations_summary(analysis_results: List[Dict[str, Any]]) -> str:
    """Generate a summary of standards violations"""
    summary = ""
    
    for result in analysis_results:
        violations = result.get('violations', [])
        
        if violations:
            summary += f"\n### 📁 {result['file_path']}\n\n"
            
            for violation in violations:
                summary += f"**Line {violation['line_number']}**: {violation['message']}\n"
                summary += f"- **Severity**: {violation['severity'].upper()}\n"
                summary += f"- **Rule**: {violation['rule_name']}\n"
                if violation.get('principle_violated'):
                    summary += f"- **Principle Violated**: {violation['principle_violated']}\n"
                summary += f"- **Current Code**:\n```\n{violation['code_snippet']}\n```\n"
                summary += f"- **Fix**: {violation['recommendation']}\n"
                summary += f"- **Corrected Code**:\n```\n{violation['after_code']}\n```\n\n"
    
    return summary if summary else "No standards violations found."

def generate_specific_recommendations_with_line_numbers(analysis_results: List[Dict[str, Any]]) -> str:
    """Generate specific recommendations with line numbers in the format requested"""
    recommendations = []
    
    # Group by file for better organization
    file_issues = {}
    for result in analysis_results:
        file_path = result['file_path']
        if file_path not in file_issues:
            file_issues[file_path] = {
                'issues': result.get('issues', []),
                'violations': result.get('violations', []),
                'recommendations': result.get('recommendations', [])
            }
    
    for file_path, data in file_issues.items():
        issues = data['issues']
        violations = data['violations']
        recs = data['recommendations']
        
        if issues or violations or recs:
            recommendations.append(f"### 📁 {file_path}")
            recommendations.append("")
            
            # Add issues with line numbers in the format that matches existing reports
            for i, issue in enumerate(issues, 1):
                recommendations.append(f"{i}. **Line {issue['line_number']}**: {issue['message']}")
                recommendations.append(f"   - **Severity**: {issue['severity'].upper()}")
                recommendations.append(f"   - **Rule**: {issue['rule_name']}")
                if issue.get('principle_violated'):
                    recommendations.append(f"   - **Principle Violated**: {issue['principle_violated']}")
                recommendations.append("")
                recommendations.append("   ```java")
                recommendations.append(f"   // Line {issue['line_number']} - Current Code:")
                recommendations.append(f"   {issue['code_snippet']}")
                recommendations.append("")
                recommendations.append(f"   // Line {issue['line_number']} - Suggested Fix:")
                recommendations.append(f"   {issue['after_code']}")
                recommendations.append("   ```")
                recommendations.append("")
            
            # Add violations with line numbers
            for i, violation in enumerate(violations, 1):
                recommendations.append(f"{i}. **Line {violation['line_number']}**: {violation['message']}")
                recommendations.append(f"   - **Severity**: {violation['severity'].upper()}")
                recommendations.append(f"   - **Rule**: {violation['rule_name']}")
                if violation.get('principle_violated'):
                    recommendations.append(f"   - **Principle Violated**: {violation['principle_violated']}")
                recommendations.append("")
                recommendations.append("   ```java")
                recommendations.append(f"   // Line {violation['line_number']} - Current Code:")
                recommendations.append(f"   {violation['code_snippet']}")
                recommendations.append("")
                recommendations.append(f"   // Line {violation['line_number']} - Corrected Code:")
                recommendations.append(f"   {violation['after_code']}")
                recommendations.append("   ```")
                recommendations.append("")
            
            # Add recommendations with line numbers
            for i, rec in enumerate(recs, 1):
                recommendations.append(f"{i}. **Line {rec['line_number']}**: {rec['explanation']}")
                recommendations.append(f"   - **Impact**: {rec['impact']}")
                recommendations.append(f"   - **Rule Applied**: {rec['rule_applied']}")
                recommendations.append("")
                recommendations.append("   ```java")
                recommendations.append(f"   // Line {rec['line_number']} - Current Code:")
                recommendations.append(f"   {rec['current_code']}")
                recommendations.append("")
                recommendations.append(f"   // Line {rec['line_number']} - Suggested Improvement:")
                recommendations.append(f"   {rec['suggested_code']}")
                recommendations.append("   ```")
                recommendations.append("")
    
    return "\n".join(recommendations) if recommendations else "No specific recommendations with line numbers found."
