"""
Enhanced Project Analyzer for Java Code Review Assistant
Analyzes entire Java project structure with multiple files
"""
import os
import glob
from typing import List, Dict, Tuple
from pathlib import Path

class JavaProjectAnalyzer:
    """
    Analyzes entire Java project structure and files
    """
    
    def __init__(self, project_root: str):
        self.project_root = project_root
        self.java_files = []
        self.project_structure = {}
        
    def scan_java_files(self) -> List[str]:
        """
        Recursively scan for all Java files in the project
        """
        java_pattern = os.path.join(self.project_root, "**", "*.java")
        java_files = glob.glob(java_pattern, recursive=True)
        
        # Filter out any files in build directories or hidden folders
        filtered_files = []
        for file_path in java_files:
            if not any(part.startswith('.') for part in Path(file_path).parts):
                if 'build' not in file_path and 'target' not in file_path:
                    filtered_files.append(file_path)
        
        self.java_files = sorted(filtered_files)
        return self.java_files
    
    def analyze_project_structure(self) -> Dict[str, any]:
        """
        Analyze the overall project structure
        """
        structure = {
            'total_files': len(self.java_files),
            'packages': set(),
            'classes': [],
            'interfaces': [],
            'enums': [],
            'file_sizes': {},
            'package_structure': {}
        }
        
        for file_path in self.java_files:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                    
                # Extract package information
                lines = content.split('\n')
                package_name = None
                class_name = None
                class_type = None
                
                for line in lines:
                    line = line.strip()
                    if line.startswith('package '):
                        package_name = line.replace('package ', '').replace(';', '').strip()
                        structure['packages'].add(package_name)
                    elif line.startswith('public class ') or line.startswith('class '):
                        class_name = line.split()[2].split('{')[0].strip()
                        class_type = 'class'
                        break
                    elif line.startswith('public interface ') or line.startswith('interface '):
                        class_name = line.split()[2].split('{')[0].strip()
                        class_type = 'interface'
                        break
                    elif line.startswith('public enum ') or line.startswith('enum '):
                        class_name = line.split()[2].split('{')[0].strip()
                        class_type = 'enum'
                        break
                
                if class_name:
                    structure['classes'].append({
                        'name': class_name,
                        'type': class_type,
                        'package': package_name,
                        'file': file_path,
                        'size': len(content)
                    })
                    
                structure['file_sizes'][file_path] = len(content)
                
                # Build package structure
                if package_name:
                    if package_name not in structure['package_structure']:
                        structure['package_structure'][package_name] = []
                    structure['package_structure'][package_name].append({
                        'file': file_path,
                        'class': class_name,
                        'type': class_type
                    })
                    
            except Exception as e:
                print(f"Error analyzing {file_path}: {e}")
                
        structure['packages'] = list(structure['packages'])
        return structure
    
    def get_file_content(self, file_path: str) -> str:
        """
        Read Java file content
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return f.read()
        except Exception as e:
            print(f"Error reading {file_path}: {e}")
            return ""
    
    def get_project_summary(self) -> str:
        """
        Generate a summary of the project structure
        """
        structure = self.analyze_project_structure()
        
        summary = f"""
# Java Project Analysis Summary

## Project Overview
- **Total Java Files**: {structure['total_files']}
- **Total Packages**: {len(structure['packages'])}
- **Total Classes**: {len([c for c in structure['classes'] if c['type'] == 'class'])}
- **Total Interfaces**: {len([c for c in structure['classes'] if c['type'] == 'interface'])}
- **Total Enums**: {len([c for c in structure['classes'] if c['type'] == 'enum'])}

## Package Structure
"""
        
        for package, files in structure['package_structure'].items():
            summary += f"\n### {package}\n"
            for file_info in files:
                summary += f"- {file_info['class']} ({file_info['type']}) - {file_info['file']}\n"
        
        return summary

def find_java_files_in_directory(directory: str) -> List[str]:
    """
    Find all Java files in a directory recursively
    """
    java_files = []
    for root, dirs, files in os.walk(directory):
        # Skip hidden directories and build directories
        dirs[:] = [d for d in dirs if not d.startswith('.') and d not in ['build', 'target', 'out']]
        
        for file in files:
            if file.endswith('.java'):
                java_files.append(os.path.join(root, file))
    
    return sorted(java_files)

def create_project_analysis_report(java_files: List[str], project_root: str) -> str:
    """
    Create a comprehensive project analysis report
    """
    analyzer = JavaProjectAnalyzer(project_root)
    analyzer.java_files = java_files
    
    structure = analyzer.analyze_project_structure()
    
    report = f"""
# Java Project Comprehensive Analysis Report

## Project Overview
- **Project Root**: {project_root}
- **Total Java Files**: {structure['total_files']}
- **Total Packages**: {len(structure['packages'])}
- **Total Classes**: {len([c for c in structure['classes'] if c['type'] == 'class'])}
- **Total Interfaces**: {len([c for c in structure['classes'] if c['type'] == 'interface'])}
- **Total Enums**: {len([c for c in structure['classes'] if c['type'] == 'enum'])}

## File Analysis
"""
    
    # Add file details
    for file_path in java_files:
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            lines = content.split('\n')
            line_count = len(lines)
            char_count = len(content)
            
            # Find class/interface/enum name
            class_name = "Unknown"
            for line in lines:
                line = line.strip()
                if any(line.startswith(prefix) for prefix in ['public class ', 'class ', 'public interface ', 'interface ', 'public enum ', 'enum ']):
                    parts = line.split()
                    if len(parts) >= 2:
                        class_name = parts[-1].split('{')[0].strip()
                    break
            
            report += f"\n### {os.path.basename(file_path)} ({class_name})\n"
            report += f"- **Path**: {file_path}\n"
            report += f"- **Lines**: {line_count}\n"
            report += f"- **Characters**: {char_count}\n"
            
        except Exception as e:
            report += f"\n### {os.path.basename(file_path)}\n"
            report += f"- **Error**: {e}\n"
    
    return report
