"""
Multi-Language Project Analyzer for Universal Code Review Assistant
Analyzes projects with multiple programming languages and frameworks
"""
import os
import glob
from typing import List, Dict, Tuple, Optional, Set
from pathlib import Path
import re
from language_detector import LanguageDetector

class MultiLanguageProjectAnalyzer:
    """
    Analyzes projects with multiple programming languages
    """
    
    def __init__(self, project_root: str):
        self.project_root = project_root
        self.language_detector = LanguageDetector(project_root)
        self.detected_languages = {}
        self.project_structure = {}
        
    def analyze_project(self) -> Dict[str, any]:
        """
        Analyze the entire project structure across all languages
        """
        print("🔍 Starting Multi-Language Project Analysis...")
        print("=" * 60)
        
        # Detect all languages
        self.detected_languages = self.language_detector.detect_languages()
        
        if not self.detected_languages:
            print("❌ No programming languages detected in the project.")
            return {}
        
        print(f"✅ Detected {len(self.detected_languages)} programming languages")
        
        # Analyze each language
        language_analysis = {}
        for language, info in self.detected_languages.items():
            print(f"\n📊 Analyzing {language.upper()} files...")
            analysis = self._analyze_language(language, info['files'])
            language_analysis[language] = analysis
        
        # Create overall project structure
        self.project_structure = {
            'total_languages': len(self.detected_languages),
            'languages': list(self.detected_languages.keys()),
            'primary_language': self.language_detector.get_primary_language(),
            'total_files': sum(info['count'] for info in self.detected_languages.values()),
            'language_analysis': language_analysis,
            'project_summary': self.language_detector.get_project_summary()
        }
        
        return self.project_structure
    
    def _analyze_language(self, language: str, files: List[str]) -> Dict[str, any]:
        """
        Analyze files for a specific language
        """
        analysis = {
            'language': language,
            'file_count': len(files),
            'files': files,
            'classes': [],
            'functions': [],
            'imports': [],
            'packages': set(),
            'frameworks': self.detected_languages[language]['frameworks'],
            'tools': self.detected_languages[language]['tools'],
            'file_sizes': {},
            'complexity_metrics': {},
            'style_issues': [],
            'documentation_issues': []
        }
        
        for file_path in files:
            try:
                with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                    content = f.read()
                
                analysis['file_sizes'][file_path] = len(content)
                
                # Language-specific analysis
                if language == 'java':
                    self._analyze_java_file(content, file_path, analysis)
                elif language == 'python':
                    self._analyze_python_file(content, file_path, analysis)
                elif language == 'javascript':
                    self._analyze_javascript_file(content, file_path, analysis)
                elif language == 'typescript':
                    self._analyze_typescript_file(content, file_path, analysis)
                elif language == 'csharp':
                    self._analyze_csharp_file(content, file_path, analysis)
                elif language == 'cpp':
                    self._analyze_cpp_file(content, file_path, analysis)
                elif language == 'go':
                    self._analyze_go_file(content, file_path, analysis)
                elif language == 'rust':
                    self._analyze_rust_file(content, file_path, analysis)
                # Add more languages as needed
                
            except Exception as e:
                print(f"Error analyzing {file_path}: {e}")
        
        analysis['packages'] = list(analysis['packages'])
        return analysis
    
    def _analyze_java_file(self, content: str, file_path: str, analysis: Dict):
        """Analyze Java file structure"""
        lines = content.split('\n')
        
        for i, line in enumerate(lines):
            line = line.strip()
            
            # Package declaration
            if line.startswith('package '):
                package = line.replace('package ', '').replace(';', '').strip()
                analysis['packages'].add(package)
            
            # Class/Interface/Enum declarations
            elif any(line.startswith(prefix) for prefix in ['public class ', 'class ', 'public interface ', 'interface ', 'public enum ', 'enum ']):
                parts = line.split()
                if len(parts) >= 2:
                    class_name = parts[-1].split('{')[0].strip()
                    class_type = 'class' if 'class' in line else 'interface' if 'interface' in line else 'enum'
                    analysis['classes'].append({
                        'name': class_name,
                        'type': class_type,
                        'file': file_path,
                        'line': i + 1
                    })
            
            # Method declarations
            elif re.match(r'^\s*(public|private|protected)?\s*(static)?\s*\w+\s+\w+\s*\(', line):
                method_match = re.search(r'(\w+)\s*\(', line)
                if method_match:
                    method_name = method_match.group(1)
                    analysis['functions'].append({
                        'name': method_name,
                        'file': file_path,
                        'line': i + 1
                    })
    
    def _analyze_python_file(self, content: str, file_path: str, analysis: Dict):
        """Analyze Python file structure"""
        lines = content.split('\n')
        
        for i, line in enumerate(lines):
            line = line.strip()
            
            # Import statements
            if line.startswith(('import ', 'from ')):
                analysis['imports'].append({
                    'import': line,
                    'file': file_path,
                    'line': i + 1
                })
            
            # Class declarations
            elif line.startswith('class '):
                class_name = line.split()[1].split('(')[0].strip()
                analysis['classes'].append({
                    'name': class_name,
                    'type': 'class',
                    'file': file_path,
                    'line': i + 1
                })
            
            # Function declarations
            elif line.startswith('def '):
                func_name = line.split()[1].split('(')[0].strip()
                analysis['functions'].append({
                    'name': func_name,
                    'file': file_path,
                    'line': i + 1
                })
    
    def _analyze_javascript_file(self, content: str, file_path: str, analysis: Dict):
        """Analyze JavaScript file structure"""
        lines = content.split('\n')
        
        for i, line in enumerate(lines):
            line = line.strip()
            
            # Import statements
            if line.startswith(('import ', 'require(')):
                analysis['imports'].append({
                    'import': line,
                    'file': file_path,
                    'line': i + 1
                })
            
            # Class declarations
            elif line.startswith('class '):
                class_name = line.split()[1].split('{')[0].strip()
                analysis['classes'].append({
                    'name': class_name,
                    'type': 'class',
                    'file': file_path,
                    'line': i + 1
                })
            
            # Function declarations
            elif re.match(r'^\s*(export\s+)?(function|const\s+\w+\s*=\s*\(|let\s+\w+\s*=\s*\()', line):
                func_match = re.search(r'(function\s+(\w+)|const\s+(\w+)|let\s+(\w+))', line)
                if func_match:
                    func_name = func_match.group(2) or func_match.group(3) or func_match.group(4)
                    analysis['functions'].append({
                        'name': func_name,
                        'file': file_path,
                        'line': i + 1
                    })
    
    def _analyze_typescript_file(self, content: str, file_path: str, analysis: Dict):
        """Analyze TypeScript file structure"""
        # Similar to JavaScript but with type annotations
        self._analyze_javascript_file(content, file_path, analysis)
    
    def _analyze_csharp_file(self, content: str, file_path: str, analysis: Dict):
        """Analyze C# file structure"""
        lines = content.split('\n')
        
        for i, line in enumerate(lines):
            line = line.strip()
            
            # Using statements
            if line.startswith('using '):
                analysis['imports'].append({
                    'import': line,
                    'file': file_path,
                    'line': i + 1
                })
            
            # Namespace declarations
            elif line.startswith('namespace '):
                namespace = line.replace('namespace ', '').replace('{', '').strip()
                analysis['packages'].add(namespace)
            
            # Class/Interface declarations
            elif any(line.startswith(prefix) for prefix in ['public class ', 'class ', 'public interface ', 'interface ']):
                parts = line.split()
                if len(parts) >= 2:
                    class_name = parts[-1].split('{')[0].strip()
                    class_type = 'class' if 'class' in line else 'interface'
                    analysis['classes'].append({
                        'name': class_name,
                        'type': class_type,
                        'file': file_path,
                        'line': i + 1
                    })
            
            # Method declarations
            elif re.match(r'^\s*(public|private|protected|internal)?\s*(static)?\s*\w+\s+\w+\s*\(', line):
                method_match = re.search(r'(\w+)\s*\(', line)
                if method_match:
                    method_name = method_match.group(1)
                    analysis['functions'].append({
                        'name': method_name,
                        'file': file_path,
                        'line': i + 1
                    })
    
    def _analyze_cpp_file(self, content: str, file_path: str, analysis: Dict):
        """Analyze C++ file structure"""
        lines = content.split('\n')
        
        for i, line in enumerate(lines):
            line = line.strip()
            
            # Include statements
            if line.startswith('#include'):
                analysis['imports'].append({
                    'import': line,
                    'file': file_path,
                    'line': i + 1
                })
            
            # Class declarations
            elif line.startswith('class '):
                class_name = line.split()[1].split('{')[0].strip()
                analysis['classes'].append({
                    'name': class_name,
                    'type': 'class',
                    'file': file_path,
                    'line': i + 1
                })
            
            # Function declarations
            elif re.match(r'^\s*\w+\s+\w+\s*\(', line):
                func_match = re.search(r'(\w+)\s*\(', line)
                if func_match:
                    func_name = func_match.group(1)
                    analysis['functions'].append({
                        'name': func_name,
                        'file': file_path,
                        'line': i + 1
                    })
    
    def _analyze_go_file(self, content: str, file_path: str, analysis: Dict):
        """Analyze Go file structure"""
        lines = content.split('\n')
        
        for i, line in enumerate(lines):
            line = line.strip()
            
            # Package declaration
            if line.startswith('package '):
                package = line.replace('package ', '').strip()
                analysis['packages'].add(package)
            
            # Import statements
            elif line.startswith('import '):
                analysis['imports'].append({
                    'import': line,
                    'file': file_path,
                    'line': i + 1
                })
            
            # Type declarations
            elif line.startswith('type '):
                type_name = line.split()[1].split(' ')[0].strip()
                analysis['classes'].append({
                    'name': type_name,
                    'type': 'type',
                    'file': file_path,
                    'line': i + 1
                })
            
            # Function declarations
            elif line.startswith('func '):
                func_name = line.split()[1].split('(')[0].strip()
                analysis['functions'].append({
                    'name': func_name,
                    'file': file_path,
                    'line': i + 1
                })
    
    def _analyze_rust_file(self, content: str, file_path: str, analysis: Dict):
        """Analyze Rust file structure"""
        lines = content.split('\n')
        
        for i, line in enumerate(lines):
            line = line.strip()
            
            # Use statements
            if line.startswith('use '):
                analysis['imports'].append({
                    'import': line,
                    'file': file_path,
                    'line': i + 1
                })
            
            # Struct/Enum declarations
            elif any(line.startswith(prefix) for prefix in ['struct ', 'enum ', 'trait ']):
                parts = line.split()
                if len(parts) >= 2:
                    type_name = parts[1].split('{')[0].strip()
                    type_type = parts[0]
                    analysis['classes'].append({
                        'name': type_name,
                        'type': type_type,
                        'file': file_path,
                        'line': i + 1
                    })
            
            # Function declarations
            elif line.startswith('fn '):
                func_name = line.split()[1].split('(')[0].strip()
                analysis['functions'].append({
                    'name': func_name,
                    'file': file_path,
                    'line': i + 1
                })
    
    def get_combined_code(self, language: Optional[str] = None) -> str:
        """
        Get combined code for analysis
        If language is specified, only include files from that language
        """
        combined_code = ""
        
        if language:
            if language in self.detected_languages:
                files = self.detected_languages[language]['files']
                for file_path in files:
                    try:
                        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                            content = f.read()
                            combined_code += f"\n\n// ===== FILE: {file_path} =====\n{content}"
                    except Exception as e:
                        print(f"Error reading {file_path}: {e}")
        else:
            # Combine all languages
            for lang, info in self.detected_languages.items():
                for file_path in info['files']:
                    try:
                        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                            content = f.read()
                            combined_code += f"\n\n// ===== {lang.upper()} FILE: {file_path} =====\n{content}"
                    except Exception as e:
                        print(f"Error reading {file_path}: {e}")
        
        return combined_code
    
    def get_project_summary(self) -> str:
        """Generate comprehensive project summary"""
        if not self.project_structure:
            return "No project analysis available."
        
        summary = f"""
# Multi-Language Project Analysis Summary

## Project Overview
- **Total Languages**: {self.project_structure['total_languages']}
- **Primary Language**: {self.project_structure['primary_language']}
- **Total Files**: {self.project_structure['total_files']}

## Language Breakdown
"""
        
        for language, info in self.detected_languages.items():
            analysis = self.project_structure['language_analysis'][language]
            summary += f"""
### {language.upper()}
- **Files**: {info['count']}
- **Classes/Types**: {len(analysis['classes'])}
- **Functions**: {len(analysis['functions'])}
- **Packages/Namespaces**: {len(analysis['packages'])}
- **Frameworks**: {', '.join(analysis['frameworks']) if analysis['frameworks'] else 'None'}
- **Tools**: {', '.join(analysis['tools']) if analysis['tools'] else 'None'}
"""
        
        return summary
