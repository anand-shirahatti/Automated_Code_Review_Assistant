"""
Coding Standards Database for Multi-Language Code Review Assistant
Contains standards, rules, and best practices for various programming languages and frameworks
"""
from typing import Dict, List, Any, Optional
from dataclasses import dataclass
from enum import Enum

class SeverityLevel(Enum):
    CRITICAL = "critical"
    MAJOR = "major"
    MINOR = "minor"
    INFO = "info"

@dataclass
class CodingRule:
    """Represents a coding standard rule"""
    id: str
    name: str
    description: str
    severity: SeverityLevel
    category: str
    language: str
    framework: Optional[str] = None
    pattern: Optional[str] = None
    example_good: Optional[str] = None
    example_bad: Optional[str] = None
    fix_suggestion: Optional[str] = None
    standard_reference: Optional[str] = None
    standard_url: Optional[str] = None
    principle: Optional[str] = None
    principle_description: Optional[str] = None

class CodingStandardsDatabase:
    """
    Comprehensive database of coding standards for multiple languages and frameworks
    """
    
    def __init__(self):
        self.rules = {}
        self._initialize_standards()
    
    def _initialize_standards(self):
        """Initialize all coding standards"""
        self._add_java_standards()
        self._add_python_standards()
        self._add_javascript_standards()
        self._add_typescript_standards()
        self._add_csharp_standards()
        self._add_cpp_standards()
        self._add_go_standards()
        self._add_rust_standards()
    
    def _add_java_standards(self):
        """Java coding standards"""
        java_rules = [
            CodingRule(
                id="java_naming_classes",
                name="Class Naming Convention",
                description="Class names should use PascalCase",
                severity=SeverityLevel.MAJOR,
                category="naming",
                language="java",
                pattern=r"class\s+[a-z]",
                example_good="class UserService { }",
                example_bad="class userService { }",
                fix_suggestion="Use PascalCase for class names",
                standard_reference="Oracle Java Code Conventions",
                standard_url="https://www.oracle.com/java/technologies/javase/codeconventions-namingconventions.html",
                principle="Consistent Naming",
                principle_description="Ensures consistent and predictable class naming across the codebase"
            ),
            CodingRule(
                id="java_naming_methods",
                name="Method Naming Convention",
                description="Method names should use camelCase",
                severity=SeverityLevel.MAJOR,
                category="naming",
                language="java",
                pattern=r"\s+[A-Z][a-zA-Z]*\s*\(",
                example_good="public void getUserName() { }",
                example_bad="public void GetUserName() { }",
                fix_suggestion="Use camelCase for method names",
                standard_reference="Oracle Java Code Conventions",
                standard_url="https://www.oracle.com/java/technologies/javase/codeconventions-namingconventions.html",
                principle="Consistent Naming",
                principle_description="Ensures consistent and predictable method naming across the codebase"
            ),
            CodingRule(
                id="java_final_variables",
                name="Final Variables",
                description="Variables that don't change should be final",
                severity=SeverityLevel.MINOR,
                category="style",
                language="java",
                pattern=r"(?!final\s+)(\w+\s+\w+\s*=)",
                example_good="final String userName = \"admin\";",
                example_bad="String userName = \"admin\";",
                fix_suggestion="Add 'final' keyword for immutable variables",
                standard_reference="Google Java Style Guide",
                standard_url="https://google.github.io/styleguide/javaguide.html",
                principle="Immutability",
                principle_description="Promotes immutability by making variables that don't change final"
            ),
            CodingRule(
                id="java_unused_imports",
                name="Unused Imports",
                description="Remove unused import statements",
                severity=SeverityLevel.MINOR,
                category="style",
                language="java",
                example_good="import java.util.List; // Used in code",
                example_bad="import java.util.ArrayList; // Not used",
                fix_suggestion="Remove unused import statements"
            ),
            CodingRule(
                id="java_brace_style",
                name="Brace Style",
                description="Use consistent brace placement",
                severity=SeverityLevel.MINOR,
                category="style",
                language="java",
                example_good="if (condition) {\n    // code\n}",
                example_bad="if (condition)\n{\n    // code\n}",
                fix_suggestion="Use opening brace on same line"
            )
        ]
        
        for rule in java_rules:
            self.rules[rule.id] = rule
    
    def _add_python_standards(self):
        """Python coding standards (PEP 8)"""
        python_rules = [
            CodingRule(
                id="python_naming_functions",
                name="Function Naming Convention",
                description="Function names should use snake_case",
                severity=SeverityLevel.MAJOR,
                category="naming",
                language="python",
                pattern=r"def\s+[A-Z]",
                example_good="def get_user_name():",
                example_bad="def GetUserName():",
                fix_suggestion="Use snake_case for function names",
                standard_reference="PEP 8 - Style Guide for Python Code",
                standard_url="https://peps.python.org/pep-0008/"
            ),
            CodingRule(
                id="python_naming_classes",
                name="Class Naming Convention",
                description="Class names should use PascalCase",
                severity=SeverityLevel.MAJOR,
                category="naming",
                language="python",
                pattern=r"class\s+[a-z]",
                example_good="class UserService:",
                example_bad="class userService:",
                fix_suggestion="Use PascalCase for class names",
                standard_reference="PEP 8 - Style Guide for Python Code",
                standard_url="https://peps.python.org/pep-0008/"
            ),
            CodingRule(
                id="python_line_length",
                name="Line Length",
                description="Lines should not exceed 79 characters",
                severity=SeverityLevel.MINOR,
                category="style",
                language="python",
                example_good="# Short line",
                example_bad="# This is a very long line that exceeds the recommended 79 character limit",
                fix_suggestion="Break long lines into multiple lines"
            ),
            CodingRule(
                id="python_imports",
                name="Import Organization",
                description="Imports should be organized and grouped",
                severity=SeverityLevel.MINOR,
                category="style",
                language="python",
                example_good="import os\nimport sys\nfrom typing import List",
                example_bad="import sys\nimport os\nfrom typing import List",
                fix_suggestion="Group standard library imports first, then third-party, then local"
            ),
            CodingRule(
                id="python_docstrings",
                name="Docstring Coverage",
                description="Public functions should have docstrings",
                severity=SeverityLevel.MAJOR,
                category="documentation",
                language="python",
                example_good="def get_user(id: int) -> User:\n    \"\"\"Get user by ID.\"\"\"",
                example_bad="def get_user(id: int) -> User:\n    pass",
                fix_suggestion="Add docstrings to public functions"
            )
        ]
        
        for rule in python_rules:
            self.rules[rule.id] = rule
    
    def _add_javascript_standards(self):
        """JavaScript coding standards"""
        js_rules = [
            CodingRule(
                id="js_naming_functions",
                name="Function Naming Convention",
                description="Function names should use camelCase",
                severity=SeverityLevel.MAJOR,
                category="naming",
                language="javascript",
                pattern=r"function\s+[A-Z]",
                example_good="function getUserName() { }",
                example_bad="function GetUserName() { }",
                fix_suggestion="Use camelCase for function names"
            ),
            CodingRule(
                id="js_semicolons",
                name="Semicolon Usage",
                description="Use semicolons consistently",
                severity=SeverityLevel.MINOR,
                category="style",
                language="javascript",
                example_good="const name = 'John';",
                example_bad="const name = 'John'",
                fix_suggestion="Add semicolons at end of statements"
            ),
            CodingRule(
                id="js_const_let",
                name="Const/Let Usage",
                description="Use const for immutable values, let for mutable",
                severity=SeverityLevel.MAJOR,
                category="style",
                language="javascript",
                example_good="const name = 'John';\nlet age = 25;",
                example_bad="var name = 'John';\nvar age = 25;",
                fix_suggestion="Use const/let instead of var"
            ),
            CodingRule(
                id="js_arrow_functions",
                name="Arrow Function Usage",
                description="Use arrow functions for short functions",
                severity=SeverityLevel.MINOR,
                category="style",
                language="javascript",
                example_good="const add = (a, b) => a + b;",
                example_bad="const add = function(a, b) { return a + b; };",
                fix_suggestion="Use arrow functions for simple operations"
            )
        ]
        
        for rule in js_rules:
            self.rules[rule.id] = rule
    
    def _add_typescript_standards(self):
        """TypeScript coding standards"""
        ts_rules = [
            CodingRule(
                id="ts_type_annotations",
                name="Type Annotations",
                description="Use explicit type annotations for function parameters and return types",
                severity=SeverityLevel.MAJOR,
                category="types",
                language="typescript",
                example_good="function add(a: number, b: number): number { return a + b; }",
                example_bad="function add(a, b) { return a + b; }",
                fix_suggestion="Add type annotations for better type safety"
            ),
            CodingRule(
                id="ts_interface_naming",
                name="Interface Naming",
                description="Interface names should use PascalCase and start with I",
                severity=SeverityLevel.MINOR,
                category="naming",
                language="typescript",
                example_good="interface IUserService { }",
                example_bad="interface userService { }",
                fix_suggestion="Use PascalCase and I prefix for interfaces"
            ),
            CodingRule(
                id="ts_strict_mode",
                name="Strict Mode",
                description="Enable strict mode for better type checking",
                severity=SeverityLevel.MAJOR,
                category="configuration",
                language="typescript",
                example_good="// tsconfig.json: \"strict\": true",
                example_bad="// tsconfig.json: \"strict\": false",
                fix_suggestion="Enable strict mode in TypeScript configuration"
            )
        ]
        
        for rule in ts_rules:
            self.rules[rule.id] = rule
    
    def _add_csharp_standards(self):
        """C# coding standards"""
        csharp_rules = [
            CodingRule(
                id="csharp_naming_methods",
                name="Method Naming Convention",
                description="Method names should use PascalCase",
                severity=SeverityLevel.MAJOR,
                category="naming",
                language="csharp",
                example_good="public void GetUserName() { }",
                example_bad="public void getUserName() { }",
                fix_suggestion="Use PascalCase for method names"
            ),
            CodingRule(
                id="csharp_naming_fields",
                name="Field Naming Convention",
                description="Private fields should use camelCase with underscore prefix",
                severity=SeverityLevel.MINOR,
                category="naming",
                language="csharp",
                example_good="private string _userName;",
                example_bad="private string userName;",
                fix_suggestion="Use underscore prefix for private fields"
            ),
            CodingRule(
                id="csharp_async_await",
                name="Async/Await Usage",
                description="Use async/await instead of .Result or .Wait()",
                severity=SeverityLevel.MAJOR,
                category="performance",
                language="csharp",
                example_good="public async Task<string> GetDataAsync() { }",
                example_bad="public string GetData() { return GetDataAsync().Result; }",
                fix_suggestion="Use async/await pattern for asynchronous operations"
            )
        ]
        
        for rule in csharp_rules:
            self.rules[rule.id] = rule
    
    def _add_cpp_standards(self):
        """C++ coding standards"""
        cpp_rules = [
            CodingRule(
                id="cpp_naming_functions",
                name="Function Naming Convention",
                description="Function names should use snake_case",
                severity=SeverityLevel.MAJOR,
                category="naming",
                language="cpp",
                example_good="void get_user_name();",
                example_bad="void getUserName();",
                fix_suggestion="Use snake_case for function names"
            ),
            CodingRule(
                id="cpp_const_correctness",
                name="Const Correctness",
                description="Use const for parameters that don't modify the object",
                severity=SeverityLevel.MAJOR,
                category="style",
                language="cpp",
                example_good="void print(const std::string& text);",
                example_bad="void print(std::string& text);",
                fix_suggestion="Use const for read-only parameters"
            ),
            CodingRule(
                id="cpp_include_guards",
                name="Include Guards",
                description="Use include guards or #pragma once",
                severity=SeverityLevel.MAJOR,
                category="style",
                language="cpp",
                example_good="#pragma once\n// or #ifndef HEADER_H",
                example_bad="// Missing include guards",
                fix_suggestion="Add include guards to prevent multiple inclusion"
            )
        ]
        
        for rule in cpp_rules:
            self.rules[rule.id] = rule
    
    def _add_go_standards(self):
        """Go coding standards"""
        go_rules = [
            CodingRule(
                id="go_naming_functions",
                name="Function Naming Convention",
                description="Public functions should use PascalCase, private should use camelCase",
                severity=SeverityLevel.MAJOR,
                category="naming",
                language="go",
                example_good="func GetUserName() string { }",
                example_bad="func getUserName() string { }",
                fix_suggestion="Use PascalCase for exported functions"
            ),
            CodingRule(
                id="go_error_handling",
                name="Error Handling",
                description="Always check and handle errors",
                severity=SeverityLevel.CRITICAL,
                category="error_handling",
                language="go",
                example_good="if err != nil {\n    return err\n}",
                example_bad="result, _ := someFunction()",
                fix_suggestion="Always handle errors explicitly"
            ),
            CodingRule(
                id="go_defer_usage",
                name="Defer Usage",
                description="Use defer for cleanup operations",
                severity=SeverityLevel.MAJOR,
                category="style",
                language="go",
                example_good="defer file.Close()",
                example_bad="file.Close() // Manual cleanup",
                fix_suggestion="Use defer for resource cleanup"
            )
        ]
        
        for rule in go_rules:
            self.rules[rule.id] = rule
    
    def _add_rust_standards(self):
        """Rust coding standards"""
        rust_rules = [
            CodingRule(
                id="rust_naming_functions",
                name="Function Naming Convention",
                description="Function names should use snake_case",
                severity=SeverityLevel.MAJOR,
                category="naming",
                language="rust",
                example_good="fn get_user_name() -> String { }",
                example_bad="fn getUserName() -> String { }",
                fix_suggestion="Use snake_case for function names"
            ),
            CodingRule(
                id="rust_ownership",
                name="Ownership Rules",
                description="Follow Rust ownership rules for memory safety",
                severity=SeverityLevel.CRITICAL,
                category="memory",
                language="rust",
                example_good="fn process_data(data: &str) -> String { }",
                example_bad="fn process_data(data: String) -> String { }",
                fix_suggestion="Use references when possible to avoid unnecessary moves"
            ),
            CodingRule(
                id="rust_error_handling",
                name="Error Handling",
                description="Use Result<T, E> for error handling",
                severity=SeverityLevel.MAJOR,
                category="error_handling",
                language="rust",
                example_good="fn parse_number(s: &str) -> Result<i32, ParseIntError> { }",
                example_bad="fn parse_number(s: &str) -> i32 { }",
                fix_suggestion="Use Result type for functions that can fail"
            )
        ]
        
        for rule in rust_rules:
            self.rules[rule.id] = rule
    
    def get_rules_for_language(self, language: str, framework: Optional[str] = None) -> List[CodingRule]:
        """Get all rules for a specific language and optional framework"""
        rules = []
        for rule in self.rules.values():
            if rule.language == language:
                if framework is None or rule.framework == framework:
                    rules.append(rule)
        return rules
    
    def get_rules_by_category(self, category: str) -> List[CodingRule]:
        """Get all rules for a specific category"""
        return [rule for rule in self.rules.values() if rule.category == category]
    
    def get_rules_by_severity(self, severity: SeverityLevel) -> List[CodingRule]:
        """Get all rules for a specific severity level"""
        return [rule for rule in self.rules.values() if rule.severity == severity]
    
    def get_rule(self, rule_id: str) -> Optional[CodingRule]:
        """Get a specific rule by ID"""
        return self.rules.get(rule_id)
    
    def get_standards_references(self, language: str, framework: Optional[str] = None) -> Dict[str, List[str]]:
        """Get standards references for a specific language"""
        rules = self.get_rules_for_language(language, framework)
        standards = {}
        
        for rule in rules:
            if rule.standard_reference:
                if rule.standard_reference not in standards:
                    standards[rule.standard_reference] = []
                if rule.standard_url and rule.standard_url not in standards[rule.standard_reference]:
                    standards[rule.standard_reference].append(rule.standard_url)
        
        return standards
    
    def get_detected_principles(self, language: str, framework: Optional[str] = None) -> Dict[str, List[str]]:
        """Get principles that are likely being used in the codebase based on detected patterns"""
        rules = self.get_rules_for_language(language, framework)
        principles = {}
        
        for rule in rules:
            if rule.principle:
                if rule.principle not in principles:
                    principles[rule.principle] = []
                if rule.principle_description and rule.principle_description not in principles[rule.principle]:
                    principles[rule.principle].append(rule.principle_description)
        
        return principles
    
    def get_all_rules(self) -> List[CodingRule]:
        """Get all rules"""
        return list(self.rules.values())
    
    def get_supported_languages(self) -> List[str]:
        """Get list of supported languages"""
        languages = set()
        for rule in self.rules.values():
            languages.add(rule.language)
        return sorted(list(languages))
    
    def get_supported_frameworks(self, language: str) -> List[str]:
        """Get list of supported frameworks for a language"""
        frameworks = set()
        for rule in self.rules.values():
            if rule.language == language and rule.framework:
                frameworks.add(rule.framework)
        return sorted(list(frameworks))

# Global instance
coding_standards = CodingStandardsDatabase()
