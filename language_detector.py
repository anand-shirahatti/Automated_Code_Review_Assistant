"""
Language Detection System for Multi-Language Code Review Assistant
Automatically detects programming languages and their frameworks/standards
"""
import os
import glob
from typing import Dict, List, Set, Optional, Tuple
from pathlib import Path
import re

class LanguageDetector:
    """
    Detects programming languages and frameworks in a project
    """
    
    # Language file extensions mapping
    LANGUAGE_EXTENSIONS = {
        'java': ['.java'],
        'python': ['.py', '.pyw', '.pyc', '.pyo'],
        'javascript': ['.js', '.jsx', '.mjs', '.cjs'],
        'typescript': ['.ts', '.tsx'],
        'csharp': ['.cs'],
        'cpp': ['.cpp', '.cc', '.cxx', '.c++', '.hpp', '.hxx', '.h++'],
        'c': ['.c', '.h'],
        'go': ['.go'],
        'rust': ['.rs'],
        'php': ['.php', '.phtml', '.php3', '.php4', '.php5'],
        'ruby': ['.rb', '.rbw'],
        'swift': ['.swift'],
        'kotlin': ['.kt', '.kts'],
        'scala': ['.scala', '.sc'],
        'dart': ['.dart'],
        'r': ['.r', '.R'],
        'matlab': ['.m'],
        'perl': ['.pl', '.pm'],
        'lua': ['.lua'],
        'shell': ['.sh', '.bash', '.zsh', '.fish'],
        'powershell': ['.ps1', '.psm1', '.psd1'],
        'sql': ['.sql'],
        'html': ['.html', '.htm', '.xhtml'],
        'css': ['.css', '.scss', '.sass', '.less'],
        'xml': ['.xml', '.xsd', '.xsl'],
        'json': ['.json'],
        'yaml': ['.yaml', '.yml'],
        'markdown': ['.md', '.markdown'],
        'dockerfile': ['Dockerfile', 'dockerfile'],
        'makefile': ['Makefile', 'makefile', 'GNUmakefile']
    }
    
    # Framework and tool detection patterns
    FRAMEWORK_PATTERNS = {
        'java': {
            'spring': ['@SpringBootApplication', '@RestController', '@Service', '@Repository', '@Component'],
            'hibernate': ['@Entity', '@Table', '@Id', '@GeneratedValue'],
            'junit': ['@Test', '@BeforeEach', '@AfterEach', 'import org.junit'],
            'maven': ['pom.xml'],
            'gradle': ['build.gradle', 'gradlew', 'gradle.properties']
        },
        'python': {
            'django': ['from django', 'INSTALLED_APPS', 'settings.py'],
            'flask': ['from flask', '@app.route', 'Flask('],
            'fastapi': ['from fastapi', '@app.get', '@app.post'],
            'pytest': ['import pytest', 'def test_', 'pytest.'],
            'requirements': ['requirements.txt', 'setup.py', 'pyproject.toml']
        },
        'javascript': {
            'react': ['import React', 'from "react"', 'JSX.Element', 'useState', 'useEffect'],
            'vue': ['import Vue', 'from "vue"', 'Vue.component', 'new Vue('],
            'angular': ['@Component', '@Injectable', 'import { Component }', 'ngOnInit'],
            'node': ['require(', 'module.exports', 'import express', 'from "express"'],
            'npm': ['package.json', 'node_modules']
        },
        'typescript': {
            'angular': ['@Component', '@Injectable', 'import { Component }', 'ngOnInit'],
            'react': ['import React', 'from "react"', 'JSX.Element', 'useState', 'useEffect'],
            'vue': ['import Vue', 'from "vue"', 'Vue.component', 'new Vue('],
            'node': ['require(', 'module.exports', 'import express', 'from "express"']
        },
        'csharp': {
            'dotnet': ['.csproj', '.sln', 'using Microsoft.', 'namespace Microsoft.'],
            'aspnet': ['@Controller', '@Route', 'using Microsoft.AspNetCore'],
            'entity': ['using Microsoft.EntityFrameworkCore', 'DbSet<', 'OnModelCreating']
        }
    }
    
    def __init__(self, project_root: str):
        self.project_root = project_root
        self.detected_languages = {}
        self.project_structure = {}
        
    def detect_languages(self) -> Dict[str, Dict]:
        """
        Detect all programming languages in the project
        Returns: Dict with language info including files, frameworks, and tools
        """
        print("🔍 Detecting programming languages...")
        
        # Scan for files by extension
        for language, extensions in self.LANGUAGE_EXTENSIONS.items():
            files = self._find_files_by_extensions(extensions)
            if files:
                frameworks = self._detect_frameworks(language, files)
                tools = self._detect_tools(language)
                
                self.detected_languages[language] = {
                    'files': files,
                    'count': len(files),
                    'frameworks': frameworks,
                    'tools': tools,
                    'extensions': extensions
                }
                
                print(f"✅ {language.upper()}: {len(files)} files")
                if frameworks:
                    print(f"   📦 Frameworks: {', '.join(frameworks)}")
                if tools:
                    print(f"   🛠️  Tools: {', '.join(tools)}")
        
        return self.detected_languages
    
    def _find_files_by_extensions(self, extensions: List[str]) -> List[str]:
        """Find files matching the given extensions"""
        files = []
        for ext in extensions:
            if ext.startswith('.'):
                pattern = os.path.join(self.project_root, "**", f"*{ext}")
            else:
                # For special files like Dockerfile, Makefile
                pattern = os.path.join(self.project_root, "**", ext)
            
            found_files = glob.glob(pattern, recursive=True)
            # Filter out hidden directories and build directories
            filtered_files = []
            for file_path in found_files:
                if not any(part.startswith('.') for part in Path(file_path).parts):
                    if not any(dir_name in file_path for dir_name in ['build', 'target', 'out', 'node_modules', '__pycache__', '.git']):
                        filtered_files.append(file_path)
            
            files.extend(filtered_files)
        
        return sorted(list(set(files)))
    
    def _detect_frameworks(self, language: str, files: List[str]) -> List[str]:
        """Detect frameworks and libraries for a specific language"""
        frameworks = []
        
        if language in self.FRAMEWORK_PATTERNS:
            # Check file contents for framework patterns
            for file_path in files[:10]:  # Check first 10 files to avoid performance issues
                try:
                    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                        content = f.read()
                        
                    for framework, patterns in self.FRAMEWORK_PATTERNS[language].items():
                        for pattern in patterns:
                            if pattern in content:
                                if framework not in frameworks:
                                    frameworks.append(framework)
                                break
                except Exception:
                    continue
        
        return frameworks
    
    def _detect_tools(self, language: str) -> List[str]:
        """Detect build tools and package managers"""
        tools = []
        
        # Check for common tool files
        tool_files = {
            'maven': ['pom.xml'],
            'gradle': ['build.gradle', 'gradlew', 'gradle.properties'],
            'npm': ['package.json', 'package-lock.json'],
            'yarn': ['yarn.lock'],
            'pip': ['requirements.txt', 'setup.py', 'pyproject.toml'],
            'composer': ['composer.json', 'composer.lock'],
            'nuget': ['.csproj', 'packages.config'],
            'cargo': ['Cargo.toml', 'Cargo.lock'],
            'go_mod': ['go.mod', 'go.sum'],
            'docker': ['Dockerfile', 'docker-compose.yml'],
            'make': ['Makefile', 'makefile']
        }
        
        for tool, files in tool_files.items():
            for file_name in files:
                pattern = os.path.join(self.project_root, "**", file_name)
                if glob.glob(pattern, recursive=True):
                    if tool not in tools:
                        tools.append(tool)
        
        return tools
    
    def get_primary_language(self) -> Optional[str]:
        """Get the primary programming language (most files)"""
        if not self.detected_languages:
            return None
        
        primary = max(self.detected_languages.items(), key=lambda x: x[1]['count'])
        return primary[0]
    
    def get_language_files(self, language: str) -> List[str]:
        """Get files for a specific language"""
        if language in self.detected_languages:
            return self.detected_languages[language]['files']
        return []
    
    def get_project_summary(self) -> str:
        """Generate a summary of detected languages and frameworks"""
        if not self.detected_languages:
            return "No programming languages detected."
        
        summary = "# Multi-Language Project Analysis Summary\n\n"
        summary += "## Detected Languages\n\n"
        
        for language, info in self.detected_languages.items():
            summary += f"### {language.upper()}\n"
            summary += f"- **Files**: {info['count']}\n"
            summary += f"- **Extensions**: {', '.join(info['extensions'])}\n"
            
            if info['frameworks']:
                summary += f"- **Frameworks**: {', '.join(info['frameworks'])}\n"
            
            if info['tools']:
                summary += f"- **Tools**: {', '.join(info['tools'])}\n"
            
            summary += "\n"
        
        return summary

def detect_project_languages(project_root: str) -> LanguageDetector:
    """
    Convenience function to detect languages in a project
    """
    detector = LanguageDetector(project_root)
    detector.detect_languages()
    return detector
