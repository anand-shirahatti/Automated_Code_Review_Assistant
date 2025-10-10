"""
Enhanced Code Analyzer with Line Number Tracking and Specific Recommendations
Provides detailed analysis with exact locations, errors, and code suggestions
"""
import os
import re
from typing import Dict, List, Tuple, Optional, Any
from dataclasses import dataclass
from pathlib import Path
import ast
import tokenize
import io

@dataclass
class CodeIssue:
    """Represents a specific code issue with location and recommendation"""
    line_number: int
    column: int
    issue_type: str  # 'error', 'warning', 'style', 'violation'
    severity: str    # 'high', 'medium', 'low'
    message: str
    code_snippet: str
    recommendation: str
    before_code: str
    after_code: str
    file_path: str
    rule_name: str
    principle_violated: Optional[str] = None

@dataclass
class CodeRecommendation:
    """Represents a specific code improvement recommendation"""
    line_number: int
    column: int
    issue_type: str
    current_code: str
    suggested_code: str
    explanation: str
    impact: str
    file_path: str
    rule_applied: str

class EnhancedCodeAnalyzer:
    """
    Enhanced code analyzer that provides specific recommendations with line numbers
    """
    
    def __init__(self):
        self.issues: List[CodeIssue] = []
        self.recommendations: List[CodeRecommendation] = []
        self.violations: List[CodeIssue] = []
        
    def analyze_file(self, file_path: str, language: str) -> Dict[str, Any]:
        """
        Analyze a single file and return detailed analysis with line numbers
        """
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
                lines = content.split('\n')
        except Exception as e:
            return {"error": f"Could not read file {file_path}: {str(e)}"}
        
        analysis = {
            "file_path": file_path,
            "language": language,
            "total_lines": len(lines),
            "issues": [],
            "recommendations": [],
            "violations": [],
            "summary": {}
        }
        
        # Language-specific analysis
        if language.lower() == 'java':
            analysis.update(self._analyze_java_file(content, lines, file_path))
        elif language.lower() == 'python':
            analysis.update(self._analyze_python_file(content, lines, file_path))
        elif language.lower() == 'javascript':
            analysis.update(self._analyze_javascript_file(content, lines, file_path))
        elif language.lower() == 'typescript':
            analysis.update(self._analyze_typescript_file(content, lines, file_path))
        else:
            analysis.update(self._analyze_generic_file(content, lines, file_path, language))
        
        return analysis
    
    def _analyze_java_file(self, content: str, lines: List[str], file_path: str) -> Dict[str, Any]:
        """Analyze Java file with specific Java rules"""
        issues = []
        recommendations = []
        violations = []
        
        for i, line in enumerate(lines, 1):
            line_issues = self._check_java_line(line, i, file_path)
            issues.extend(line_issues)
            
            line_recommendations = self._get_java_recommendations(line, i, file_path)
            recommendations.extend(line_recommendations)
            
            line_violations = self._check_java_violations(line, i, file_path)
            violations.extend(line_violations)
        
        return {
            "issues": [self._issue_to_dict(issue) for issue in issues],
            "recommendations": [self._recommendation_to_dict(rec) for rec in recommendations],
            "violations": [self._issue_to_dict(violation) for violation in violations],
            "summary": {
                "total_issues": len(issues),
                "total_recommendations": len(recommendations),
                "total_violations": len(violations),
                "critical_issues": len([i for i in issues if i.severity == 'high']),
                "style_issues": len([i for i in issues if i.issue_type == 'style']),
                "naming_violations": len([i for i in violations if 'naming' in i.rule_name.lower()])
            }
        }
    
    def _check_java_line(self, line: str, line_num: int, file_path: str) -> List[CodeIssue]:
        """Check a single Java line for issues"""
        issues = []
        
        # Check for common Java issues
        if 'public class' in line and not line.strip().endswith('{'):
            issues.append(CodeIssue(
                line_number=line_num,
                column=0,
                issue_type='style',
                severity='medium',
                message='Class declaration should end with opening brace on same line',
                code_snippet=line.strip(),
                recommendation='Move opening brace to same line as class declaration',
                before_code=line.strip(),
                after_code=line.strip() + ' {',
                file_path=file_path,
                rule_name='Java Class Declaration Style'
            ))
        
        # Check for naming conventions
        if 'public class' in line:
            class_name = re.search(r'class\s+(\w+)', line)
            if class_name:
                name = class_name.group(1)
                if not name[0].isupper():
                    issues.append(CodeIssue(
                        line_number=line_num,
                        column=line.find(name),
                        issue_type='violation',
                        severity='high',
                        message=f'Class name "{name}" should start with uppercase letter',
                        code_snippet=line.strip(),
                        recommendation=f'Rename class to "{name.capitalize()}"',
                        before_code=line.strip(),
                        after_code=line.replace(name, name.capitalize()),
                        file_path=file_path,
                        rule_name='Java Class Naming Convention',
                        principle_violated='Consistent Naming'
                    ))
        
        # Check for method naming
        if 'public void' in line or 'private void' in line or 'protected void' in line:
            method_name = re.search(r'(public|private|protected)\s+\w+\s+(\w+)\s*\(', line)
            if method_name:
                name = method_name.group(2)
                if not name[0].islower():
                    issues.append(CodeIssue(
                        line_number=line_num,
                        column=line.find(name),
                        issue_type='violation',
                        severity='high',
                        message=f'Method name "{name}" should start with lowercase letter',
                        code_snippet=line.strip(),
                        recommendation=f'Rename method to "{name[0].lower() + name[1:]}"',
                        before_code=line.strip(),
                        after_code=line.replace(name, name[0].lower() + name[1:]),
                        file_path=file_path,
                        rule_name='Java Method Naming Convention',
                        principle_violated='Consistent Naming'
                    ))
        
        # Check for line length
        if len(line) > 120:
            issues.append(CodeIssue(
                line_number=line_num,
                column=120,
                issue_type='style',
                severity='low',
                message=f'Line too long ({len(line)} characters, max 120)',
                code_snippet=line.strip(),
                recommendation='Break long line into multiple lines',
                before_code=line.strip(),
                after_code='// Break this line into multiple lines',
                file_path=file_path,
                rule_name='Java Line Length'
            ))
        
        return issues
    
    def _get_java_recommendations(self, line: str, line_num: int, file_path: str) -> List[CodeRecommendation]:
        """Get Java-specific recommendations"""
        recommendations = []
        
        # Recommend adding Javadoc for public methods
        if 'public' in line and ('void' in line or 'return' in line) and 'class' not in line:
            if not any('@param' in prev_line or '@return' in prev_line for prev_line in [line]):
                recommendations.append(CodeRecommendation(
                    line_number=line_num,
                    column=0,
                    issue_type='documentation',
                    current_code=line.strip(),
                    suggested_code=f'    /**\n     * TODO: Add method description\n     * @param TODO: Add parameter descriptions\n     * @return TODO: Add return description\n     */\n{line.strip()}',
                    explanation='Public methods should have Javadoc documentation',
                    impact='Improves code documentation and maintainability',
                    file_path=file_path,
                    rule_applied='Java Documentation Standards'
                ))
        
        return recommendations
    
    def _check_java_violations(self, line: str, line_num: int, file_path: str) -> List[CodeIssue]:
        """Check for Java coding standard violations"""
        violations = []
        
        # Check for magic numbers
        magic_numbers = re.findall(r'\b\d+\b', line)
        for num in magic_numbers:
            if num not in ['0', '1', '2']:  # Common exceptions
                violations.append(CodeIssue(
                    line_number=line_num,
                    column=line.find(num),
                    issue_type='violation',
                    severity='medium',
                    message=f'Magic number "{num}" should be replaced with named constant',
                    code_snippet=line.strip(),
                    recommendation=f'Replace {num} with a named constant (e.g., MAX_RETRIES = {num})',
                    before_code=line.strip(),
                    after_code=line.replace(num, 'CONSTANT_NAME'),
                    file_path=file_path,
                    rule_name='Java Magic Number Avoidance',
                    principle_violated='Clean Code'
                ))
        
        return violations
    
    def _analyze_python_file(self, content: str, lines: List[str], file_path: str) -> Dict[str, Any]:
        """Analyze Python file with specific Python rules"""
        issues = []
        recommendations = []
        violations = []
        
        for i, line in enumerate(lines, 1):
            line_issues = self._check_python_line(line, i, file_path)
            issues.extend(line_issues)
            
            line_recommendations = self._get_python_recommendations(line, i, file_path)
            recommendations.extend(line_recommendations)
            
            line_violations = self._check_python_violations(line, i, file_path)
            violations.extend(line_violations)
        
        return {
            "issues": [self._issue_to_dict(issue) for issue in issues],
            "recommendations": [self._recommendation_to_dict(rec) for rec in recommendations],
            "violations": [self._issue_to_dict(violation) for violation in violations],
            "summary": {
                "total_issues": len(issues),
                "total_recommendations": len(recommendations),
                "total_violations": len(violations),
                "critical_issues": len([i for i in issues if i.severity == 'high']),
                "style_issues": len([i for i in issues if i.issue_type == 'style']),
                "naming_violations": len([i for i in violations if 'naming' in i.rule_name.lower()])
            }
        }
    
    def _check_python_line(self, line: str, line_num: int, file_path: str) -> List[CodeIssue]:
        """Check a single Python line for issues"""
        issues = []
        
        # Check for line length (PEP 8)
        if len(line) > 79:
            issues.append(CodeIssue(
                line_number=line_num,
                column=79,
                issue_type='style',
                severity='low',
                message=f'Line too long ({len(line)} characters, max 79)',
                code_snippet=line.strip(),
                recommendation='Break long line into multiple lines',
                before_code=line.strip(),
                after_code='# Break this line into multiple lines',
                file_path=file_path,
                rule_name='Python Line Length (PEP 8)'
            ))
        
        # Check for function naming
        if line.strip().startswith('def '):
            func_name = re.search(r'def\s+(\w+)', line)
            if func_name:
                name = func_name.group(1)
                if not name.islower() or '_' not in name:
                    if not name.islower():
                        issues.append(CodeIssue(
                            line_number=line_num,
                            column=line.find(name),
                            issue_type='violation',
                            severity='high',
                            message=f'Function name "{name}" should be lowercase with underscores',
                            code_snippet=line.strip(),
                            recommendation=f'Rename function to "{name.lower()}"',
                            before_code=line.strip(),
                            after_code=line.replace(name, name.lower()),
                            file_path=file_path,
                            rule_name='Python Function Naming (PEP 8)',
                            principle_violated='Consistent Naming'
                        ))
        
        return issues
    
    def _get_python_recommendations(self, line: str, line_num: int, file_path: str) -> List[CodeRecommendation]:
        """Get Python-specific recommendations"""
        recommendations = []
        
        # Recommend docstrings for functions
        if line.strip().startswith('def '):
            recommendations.append(CodeRecommendation(
                line_number=line_num,
                column=0,
                issue_type='documentation',
                current_code=line.strip(),
                suggested_code=f'{line.strip()}\n    """TODO: Add function description\n    \n    Args:\n        TODO: Add parameter descriptions\n    \n    Returns:\n        TODO: Add return description\n    """',
                explanation='Functions should have docstrings following PEP 257',
                impact='Improves code documentation and maintainability',
                file_path=file_path,
                rule_applied='Python Docstring Standards (PEP 257)'
            ))
        
        return recommendations
    
    def _check_python_violations(self, line: str, line_num: int, file_path: str) -> List[CodeIssue]:
        """Check for Python coding standard violations"""
        violations = []
        
        # Check for unused imports (basic check)
        if line.strip().startswith('import ') or line.strip().startswith('from '):
            if '#' in line and 'unused' in line.lower():
                violations.append(CodeIssue(
                    line_number=line_num,
                    column=0,
                    issue_type='violation',
                    severity='medium',
                    message='Unused import detected',
                    code_snippet=line.strip(),
                    recommendation='Remove unused import',
                    before_code=line.strip(),
                    after_code='# Removed unused import',
                    file_path=file_path,
                    rule_name='Python Unused Import',
                    principle_violated='Clean Code'
                ))
        
        return violations
    
    def _analyze_javascript_file(self, content: str, lines: List[str], file_path: str) -> Dict[str, Any]:
        """Analyze JavaScript file with specific JavaScript rules"""
        issues = []
        recommendations = []
        violations = []
        
        for i, line in enumerate(lines, 1):
            line_issues = self._check_javascript_line(line, i, file_path)
            issues.extend(line_issues)
            
            line_recommendations = self._get_javascript_recommendations(line, i, file_path)
            recommendations.extend(line_recommendations)
            
            line_violations = self._check_javascript_violations(line, i, file_path)
            violations.extend(line_violations)
        
        return {
            "issues": [self._issue_to_dict(issue) for issue in issues],
            "recommendations": [self._recommendation_to_dict(rec) for rec in recommendations],
            "violations": [self._issue_to_dict(violation) for violation in violations],
            "summary": {
                "total_issues": len(issues),
                "total_recommendations": len(recommendations),
                "total_violations": len(violations),
                "critical_issues": len([i for i in issues if i.severity == 'high']),
                "style_issues": len([i for i in issues if i.issue_type == 'style']),
                "naming_violations": len([i for i in violations if 'naming' in i.rule_name.lower()])
            }
        }
    
    def _check_javascript_line(self, line: str, line_num: int, file_path: str) -> List[CodeIssue]:
        """Check a single JavaScript line for issues"""
        issues = []
        
        # Check for var usage (should use let/const)
        if 'var ' in line:
            issues.append(CodeIssue(
                line_number=line_num,
                column=line.find('var'),
                issue_type='style',
                severity='medium',
                message='Use let or const instead of var',
                code_snippet=line.strip(),
                recommendation='Replace var with let or const',
                before_code=line.strip(),
                after_code=line.replace('var ', 'const '),
                file_path=file_path,
                rule_name='JavaScript Variable Declaration'
            ))
        
        # Check for function naming
        if 'function ' in line:
            func_name = re.search(r'function\s+(\w+)', line)
            if func_name:
                name = func_name.group(1)
                if not name[0].isupper():
                    issues.append(CodeIssue(
                        line_number=line_num,
                        column=line.find(name),
                        issue_type='violation',
                        severity='high',
                        message=f'Function name "{name}" should start with uppercase letter',
                        code_snippet=line.strip(),
                        recommendation=f'Rename function to "{name.capitalize()}"',
                        before_code=line.strip(),
                        after_code=line.replace(name, name.capitalize()),
                        file_path=file_path,
                        rule_name='JavaScript Function Naming',
                        principle_violated='Consistent Naming'
                    ))
        
        return issues
    
    def _get_javascript_recommendations(self, line: str, line_num: int, file_path: str) -> List[CodeRecommendation]:
        """Get JavaScript-specific recommendations"""
        recommendations = []
        
        # Recommend JSDoc for functions
        if 'function ' in line:
            recommendations.append(CodeRecommendation(
                line_number=line_num,
                column=0,
                issue_type='documentation',
                current_code=line.strip(),
                suggested_code=f'/**\n * TODO: Add function description\n * @param {{type}} paramName - TODO: Add parameter description\n * @returns {{type}} TODO: Add return description\n */\n{line.strip()}',
                explanation='Functions should have JSDoc documentation',
                impact='Improves code documentation and IDE support',
                file_path=file_path,
                rule_applied='JavaScript Documentation Standards'
            ))
        
        return recommendations
    
    def _check_javascript_violations(self, line: str, line_num: int, file_path: str) -> List[CodeIssue]:
        """Check for JavaScript coding standard violations"""
        violations = []
        
        # Check for == instead of ===
        if ' == ' in line:
            violations.append(CodeIssue(
                line_number=line_num,
                column=line.find(' == '),
                issue_type='violation',
                severity='high',
                message='Use strict equality (===) instead of loose equality (==)',
                code_snippet=line.strip(),
                recommendation='Replace == with ===',
                before_code=line.strip(),
                after_code=line.replace(' == ', ' === '),
                file_path=file_path,
                rule_name='JavaScript Strict Equality',
                principle_violated='Clean Code'
            ))
        
        return violations
    
    def _analyze_typescript_file(self, content: str, lines: List[str], file_path: str) -> Dict[str, Any]:
        """Analyze TypeScript file with specific TypeScript rules"""
        # Similar to JavaScript but with TypeScript-specific rules
        return self._analyze_javascript_file(content, lines, file_path)
    
    def _analyze_generic_file(self, content: str, lines: List[str], file_path: str, language: str) -> Dict[str, Any]:
        """Analyze generic file with basic rules"""
        issues = []
        recommendations = []
        violations = []
        
        for i, line in enumerate(lines, 1):
            # Basic line length check
            if len(line) > 100:
                issues.append(CodeIssue(
                    line_number=i,
                    column=100,
                    issue_type='style',
                    severity='low',
                    message=f'Line too long ({len(line)} characters)',
                    code_snippet=line.strip(),
                    recommendation='Consider breaking long line',
                    before_code=line.strip(),
                    after_code='// Break this line',
                    file_path=file_path,
                    rule_name='Generic Line Length'
                ))
        
        return {
            "issues": [self._issue_to_dict(issue) for issue in issues],
            "recommendations": [self._recommendation_to_dict(rec) for rec in recommendations],
            "violations": [self._issue_to_dict(violation) for violation in violations],
            "summary": {
                "total_issues": len(issues),
                "total_recommendations": len(recommendations),
                "total_violations": len(violations),
                "critical_issues": len([i for i in issues if i.severity == 'high']),
                "style_issues": len([i for i in issues if i.issue_type == 'style']),
                "naming_violations": 0
            }
        }
    
    def _issue_to_dict(self, issue: CodeIssue) -> Dict[str, Any]:
        """Convert CodeIssue to dictionary"""
        return {
            "line_number": issue.line_number,
            "column": issue.column,
            "issue_type": issue.issue_type,
            "severity": issue.severity,
            "message": issue.message,
            "code_snippet": issue.code_snippet,
            "recommendation": issue.recommendation,
            "before_code": issue.before_code,
            "after_code": issue.after_code,
            "file_path": issue.file_path,
            "rule_name": issue.rule_name,
            "principle_violated": issue.principle_violated
        }
    
    def _recommendation_to_dict(self, rec: CodeRecommendation) -> Dict[str, Any]:
        """Convert CodeRecommendation to dictionary"""
        return {
            "line_number": rec.line_number,
            "column": rec.column,
            "issue_type": rec.issue_type,
            "current_code": rec.current_code,
            "suggested_code": rec.suggested_code,
            "explanation": rec.explanation,
            "impact": rec.impact,
            "file_path": rec.file_path,
            "rule_applied": rec.rule_applied
        }
    
    def generate_detailed_report(self, analysis_results: List[Dict[str, Any]]) -> str:
        """Generate a detailed report with line numbers and specific recommendations"""
        report = "## 🔍 Enhanced Code Analysis with Line Numbers\n\n"
        report += "### 📊 Analysis Summary\n\n"
        
        total_issues = sum(len(result.get('issues', [])) for result in analysis_results)
        total_recommendations = sum(len(result.get('recommendations', [])) for result in analysis_results)
        total_violations = sum(len(result.get('violations', [])) for result in analysis_results)
        
        report += f"- **Total Issues Found**: {total_issues}\n"
        report += f"- **Total Recommendations**: {total_recommendations}\n"
        report += f"- **Total Violations**: {total_violations}\n\n"
        
        for result in analysis_results:
            if not result.get('issues') and not result.get('recommendations') and not result.get('violations'):
                continue
                
            report += f"## 📁 {result['file_path']}\n\n"
            
            # Issues section
            if result.get('issues'):
                report += "### ⚠️ Issues Found\n\n"
                for issue in result['issues']:
                    report += f"**Line {issue['line_number']}**: {issue['message']}\n"
                    report += f"- **Severity**: {issue['severity'].upper()}\n"
                    report += f"- **Type**: {issue['issue_type']}\n"
                    report += f"- **Rule**: {issue['rule_name']}\n"
                    if issue.get('principle_violated'):
                        report += f"- **Principle Violated**: {issue['principle_violated']}\n"
                    report += f"- **Current Code (Line {issue['line_number']})**:\n```java\n{issue['code_snippet']}\n```\n"
                    report += f"- **Recommendation**: {issue['recommendation']}\n"
                    report += f"- **Suggested Fix (Line {issue['line_number']})**:\n```java\n{issue['after_code']}\n```\n\n"
            
            # Violations section
            if result.get('violations'):
                report += "### 🚫 Standards Violations\n\n"
                for violation in result['violations']:
                    report += f"**Line {violation['line_number']}**: {violation['message']}\n"
                    report += f"- **Severity**: {violation['severity'].upper()}\n"
                    report += f"- **Rule**: {violation['rule_name']}\n"
                    if violation.get('principle_violated'):
                        report += f"- **Principle Violated**: {violation['principle_violated']}\n"
                    report += f"- **Current Code (Line {violation['line_number']})**:\n```java\n{violation['code_snippet']}\n```\n"
                    report += f"- **Fix**: {violation['recommendation']}\n"
                    report += f"- **Corrected Code (Line {violation['line_number']})**:\n```java\n{violation['after_code']}\n```\n\n"
            
            # Recommendations section
            if result.get('recommendations'):
                report += "### 💡 Improvement Recommendations\n\n"
                for rec in result['recommendations']:
                    report += f"**Line {rec['line_number']}**: {rec['explanation']}\n"
                    report += f"- **Impact**: {rec['impact']}\n"
                    report += f"- **Rule Applied**: {rec['rule_applied']}\n"
                    report += f"- **Current Code (Line {rec['line_number']})**:\n```java\n{rec['current_code']}\n```\n"
                    report += f"- **Suggested Improvement (Line {rec['line_number']})**:\n```java\n{rec['suggested_code']}\n```\n\n"
        
        return report

# Global instance
enhanced_analyzer = EnhancedCodeAnalyzer()
