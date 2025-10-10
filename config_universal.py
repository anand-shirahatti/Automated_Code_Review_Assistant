"""
Universal Configuration System for Multi-Language Code Review Assistant
Supports configuration for different programming languages and frameworks
"""
import os
from typing import Dict, List, Optional, Any
from dataclasses import dataclass
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

@dataclass
class LanguageConfig:
    """Configuration for a specific programming language"""
    name: str
    extensions: List[str]
    complexity_threshold: int
    documentation_standard: str
    style_guide: str
    frameworks: List[str]
    tools: List[str]
    max_line_length: int
    indent_size: int
    use_semicolons: bool
    comment_style: str

class UniversalConfig:
    """
    Universal configuration system for multi-language support
    """
    
    def __init__(self):
        # OpenAI Configuration
        self.OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
        self.OPENAI_MODEL_NAME = os.getenv("OPENAI_MODEL_NAME", "gpt-4o")
        
        # Agent Configuration
        self.AGENT_TEMPERATURE = 0.1
        self.AGENT_MAX_ITERATIONS = 3
        
        # Output Configuration
        self.OUTPUT_DIR = "reports"
        
        # Language-specific configurations
        self.language_configs = self._initialize_language_configs()
        
        # Analysis thresholds
        self.analysis_thresholds = {
            'complexity': {
                'java': 10,
                'python': 8,
                'javascript': 8,
                'typescript': 8,
                'csharp': 10,
                'cpp': 8,
                'go': 8,
                'rust': 8
            },
            'documentation': {
                'java': 0.8,
                'python': 0.8,
                'javascript': 0.7,
                'typescript': 0.8,
                'csharp': 0.8,
                'cpp': 0.7,
                'go': 0.8,
                'rust': 0.8
            },
            'style': {
                'java': 0.9,
                'python': 0.9,
                'javascript': 0.8,
                'typescript': 0.8,
                'csharp': 0.9,
                'cpp': 0.8,
                'go': 0.9,
                'rust': 0.9
            }
        }
    
    def _initialize_language_configs(self) -> Dict[str, LanguageConfig]:
        """Initialize language-specific configurations"""
        configs = {}
        
        # Java Configuration
        configs['java'] = LanguageConfig(
            name='Java',
            extensions=['.java'],
            complexity_threshold=10,
            documentation_standard='Javadoc',
            style_guide='Google Java Style Guide',
            frameworks=['spring', 'hibernate', 'junit', 'maven', 'gradle'],
            tools=['maven', 'gradle', 'eclipse', 'intellij'],
            max_line_length=120,
            indent_size=4,
            use_semicolons=True,
            comment_style='//'
        )
        
        # Python Configuration
        configs['python'] = LanguageConfig(
            name='Python',
            extensions=['.py', '.pyw'],
            complexity_threshold=8,
            documentation_standard='PEP 257 Docstrings',
            style_guide='PEP 8',
            frameworks=['django', 'flask', 'fastapi', 'pytest'],
            tools=['pip', 'conda', 'poetry', 'pytest'],
            max_line_length=79,
            indent_size=4,
            use_semicolons=False,
            comment_style='#'
        )
        
        # JavaScript Configuration
        configs['javascript'] = LanguageConfig(
            name='JavaScript',
            extensions=['.js', '.jsx', '.mjs'],
            complexity_threshold=8,
            documentation_standard='JSDoc',
            style_guide='Airbnb JavaScript Style Guide',
            frameworks=['react', 'vue', 'angular', 'node'],
            tools=['npm', 'yarn', 'webpack', 'babel'],
            max_line_length=100,
            indent_size=2,
            use_semicolons=True,
            comment_style='//'
        )
        
        # TypeScript Configuration
        configs['typescript'] = LanguageConfig(
            name='TypeScript',
            extensions=['.ts', '.tsx'],
            complexity_threshold=8,
            documentation_standard='JSDoc with TypeScript',
            style_guide='TypeScript Style Guide',
            frameworks=['angular', 'react', 'vue', 'node'],
            tools=['npm', 'yarn', 'typescript', 'tsc'],
            max_line_length=100,
            indent_size=2,
            use_semicolons=True,
            comment_style='//'
        )
        
        # C# Configuration
        configs['csharp'] = LanguageConfig(
            name='C#',
            extensions=['.cs'],
            complexity_threshold=10,
            documentation_standard='XML Documentation Comments',
            style_guide='Microsoft C# Style Guide',
            frameworks=['dotnet', 'aspnet', 'entity'],
            tools=['nuget', 'msbuild', 'visual studio'],
            max_line_length=120,
            indent_size=4,
            use_semicolons=True,
            comment_style='//'
        )
        
        # C++ Configuration
        configs['cpp'] = LanguageConfig(
            name='C++',
            extensions=['.cpp', '.cc', '.cxx', '.hpp'],
            complexity_threshold=8,
            documentation_standard='Doxygen',
            style_guide='Google C++ Style Guide',
            frameworks=[],
            tools=['cmake', 'make', 'gcc', 'clang'],
            max_line_length=100,
            indent_size=2,
            use_semicolons=True,
            comment_style='//'
        )
        
        # Go Configuration
        configs['go'] = LanguageConfig(
            name='Go',
            extensions=['.go'],
            complexity_threshold=8,
            documentation_standard='Go Doc Comments',
            style_guide='Effective Go',
            frameworks=[],
            tools=['go', 'gofmt', 'golint', 'go mod'],
            max_line_length=100,
            indent_size=4,
            use_semicolons=False,
            comment_style='//'
        )
        
        # Rust Configuration
        configs['rust'] = LanguageConfig(
            name='Rust',
            extensions=['.rs'],
            complexity_threshold=8,
            documentation_standard='Rust Doc Comments',
            style_guide='Rust Style Guide',
            frameworks=[],
            tools=['cargo', 'rustfmt', 'clippy'],
            max_line_length=100,
            indent_size=4,
            use_semicolons=True,
            comment_style='//'
        )
        
        return configs
    
    def get_language_config(self, language: str) -> Optional[LanguageConfig]:
        """Get configuration for a specific language"""
        return self.language_configs.get(language.lower())
    
    def get_supported_languages(self) -> List[str]:
        """Get list of supported languages"""
        return list(self.language_configs.keys())
    
    def get_complexity_threshold(self, language: str) -> int:
        """Get complexity threshold for a language"""
        return self.analysis_thresholds['complexity'].get(language, 8)
    
    def get_documentation_threshold(self, language: str) -> float:
        """Get documentation threshold for a language"""
        return self.analysis_thresholds['documentation'].get(language, 0.8)
    
    def get_style_threshold(self, language: str) -> float:
        """Get style threshold for a language"""
        return self.analysis_thresholds['style'].get(language, 0.8)
    
    def get_frameworks_for_language(self, language: str) -> List[str]:
        """Get supported frameworks for a language"""
        config = self.get_language_config(language)
        return config.frameworks if config else []
    
    def get_tools_for_language(self, language: str) -> List[str]:
        """Get supported tools for a language"""
        config = self.get_language_config(language)
        return config.tools if config else []
    
    def update_threshold(self, language: str, category: str, value: Any):
        """Update analysis threshold for a language"""
        if language in self.analysis_thresholds[category]:
            self.analysis_thresholds[category][language] = value
    
    def add_language_config(self, language: str, config: LanguageConfig):
        """Add configuration for a new language"""
        self.language_configs[language.lower()] = config
    
    def get_analysis_summary(self) -> str:
        """Get summary of all configurations"""
        summary = "# Universal Code Review Configuration Summary\n\n"
        summary += f"## Supported Languages: {len(self.language_configs)}\n\n"
        
        for language, config in self.language_configs.items():
            summary += f"### {config.name}\n"
            summary += f"- **Extensions**: {', '.join(config.extensions)}\n"
            summary += f"- **Complexity Threshold**: {config.complexity_threshold}\n"
            summary += f"- **Documentation Standard**: {config.documentation_standard}\n"
            summary += f"- **Style Guide**: {config.style_guide}\n"
            summary += f"- **Frameworks**: {', '.join(config.frameworks) if config.frameworks else 'None'}\n"
            summary += f"- **Tools**: {', '.join(config.tools) if config.tools else 'None'}\n"
            summary += f"- **Max Line Length**: {config.max_line_length}\n"
            summary += f"- **Indent Size**: {config.indent_size}\n"
            summary += f"- **Use Semicolons**: {config.use_semicolons}\n"
            summary += f"- **Comment Style**: {config.comment_style}\n\n"
        
        return summary

# Global configuration instance
config = UniversalConfig()

# Backward compatibility exports
OPENAI_API_KEY = config.OPENAI_API_KEY
OPENAI_MODEL_NAME = config.OPENAI_MODEL_NAME
AGENT_TEMPERATURE = config.AGENT_TEMPERATURE
AGENT_MAX_ITERATIONS = config.AGENT_MAX_ITERATIONS
OUTPUT_DIR = config.OUTPUT_DIR
REPORT_FILENAME = "CODE_REVIEW_REPORT.md"

# Language-specific thresholds (backward compatibility)
MAX_COMPLEXITY_THRESHOLD = 10
MIN_JAVADOC_COVERAGE = 0.8
