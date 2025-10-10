# 🌍 Universal Automated Code Review Assistant

A sophisticated Multi-Agent System built with CrewAI that automatically analyzes projects in multiple programming languages for quality metrics, style violations, complexity issues, and documentation coverage. The system provides comprehensive project-wide code reviews with cross-language consistency analysis and architectural insights.

## 📋 Problem Statement

Code reviews are essential for maintaining software quality, but they can be time-consuming and inconsistent when done manually. This project addresses the challenge of providing comprehensive, consistent, and professional code reviews for applications written in multiple programming languages. The system automates the tedious aspects of code review while ensuring that critical quality metrics are analyzed systematically, helping development teams maintain high code standards and catch issues early in the development process across different languages and frameworks.

## 🛠️ Tech Stack

- **Programming Language**: Python 3.8+
- **Framework**: CrewAI (Multi-Agent System framework)
- **LLM**: OpenAI GPT-4o
- **Additional Libraries**: LangChain, Pydantic, python-dotenv

## 🤖 Multi-Agent System Design

### The Crew (Agents)

**Universal Linter Agent - Multi-Language Style & Convention Enforcer**
- **Role**: Analyzes code for style violations and formatting issues across multiple programming languages
- **Goal**: Ensure code follows language-specific coding standards and best practices
- **Backstory**: An experienced developer with 5+ years of experience across multiple programming languages, passionate about clean, readable code

**Universal Complexity Agent - Multi-Language Architectural Analyst**
- **Role**: Measures function complexity and architectural issues across different languages
- **Goal**: Identify methods that violate clean code principles and need refactoring
- **Backstory**: A senior software architect with extensive experience across multiple languages, expert in SOLID principles and language-specific patterns

**Universal Documentation Agent - Multi-Language Documentation Validator**
- **Role**: Ensures comprehensive documentation coverage and quality across different languages
- **Goal**: Validate API documentation completeness and clarity using language-specific standards
- **Backstory**: A technical writer and developer with expertise in API design and documentation across multiple programming languages

**Summary Agent - Review Report Synthesizer**
- **Role**: Compiles findings into a comprehensive, prioritized report
- **Goal**: Create actionable, professional code review reports
- **Backstory**: A senior team lead with extensive code review experience across multiple languages, expert at synthesizing technical feedback

### The Process (Tasks & Workflow)

**Multi-Language Project Analysis Mode:**
- **T1: Multi-Language Style Check** (Universal Linter Agent) - Analyzes style consistency across all languages
- **T2: Multi-Language Complexity Analysis** (Universal Complexity Agent) - Evaluates architecture and cross-language complexity
- **T3: Multi-Language Documentation Validation** (Universal Doc Agent) - Checks documentation coverage across all languages
- **T4: Multi-Language Review Synthesis** (Summary Agent) - Creates comprehensive project-wide report

**Workflow Process:**
```
Multi-Language Code/Project Input
       ↓
   ┌─────────────────────────────────────┐
   │        Parallel Analysis            │
   │  ┌─────────┐ ┌─────────┐ ┌─────────┐│
   │  │  T1:    │ │  T2:    │ │  T3:    ││
   │  │ Style   │ │Complexity│ │Document ││
   │  │ Check   │ │Analysis │ │Analysis ││
   │  └─────────┘ └─────────┘ └─────────┘│
   └─────────────────────────────────────┘
       ↓
   ┌─────────────────────────────────────┐
   │     Sequential Synthesis            │
   │         T4: Final Report            │
   └─────────────────────────────────────┘
       ↓
   MULTI_LANGUAGE_CODE_REVIEW_REPORT.md
   / [LANGUAGE]_CODE_REVIEW_REPORT.md
```

### The Outcome

The system generates comprehensive code review reports:

**Project Analysis:**
- `PROJECT_CODE_REVIEW_REPORT.md` - Comprehensive project-wide analysis
- Project architecture overview
- Cross-file consistency analysis
- Package organization assessment
- Project-wide refactoring recommendations
- Team action items and priorities

### Why a Multi-Agent System?

This project uses a Multi-Agent System instead of a single monolithic AI call for several key reasons:

1. **Specialization**: Each agent has deep expertise in a specific domain (style, complexity, documentation), leading to more accurate and detailed analysis than a general-purpose agent.

2. **Modularity**: The system can be easily extended by adding new specialized agents (e.g., Security Agent, Performance Agent) without affecting existing functionality.

3. **Parallel Processing**: Multiple agents can analyze different aspects simultaneously, significantly reducing processing time compared to sequential analysis.

4. **Fault Tolerance**: If one agent fails, the others continue working, ensuring partial results are still available.

5. **Scalability**: Each agent can be optimized independently, and the system can be distributed across multiple machines if needed.

6. **Maintainability**: Changes to one agent's logic don't affect others, making the system easier to maintain and update.

7. **Project Analysis**: The system can analyze entire Java projects with multiple files, providing cross-file consistency analysis and project-wide architectural insights.

## 🌍 Supported Programming Languages

The Universal Code Review Assistant supports the following programming languages and frameworks:

### Core Languages
- **Java** - Javadoc, Spring, Hibernate, Maven, Gradle
- **Python** - PEP 8, Django, Flask, FastAPI, pytest
- **JavaScript** - JSDoc, React, Vue, Angular, Node.js
- **TypeScript** - JSDoc with TypeScript, Angular, React, Vue
- **C#** - XML Documentation, .NET, ASP.NET, Entity Framework
- **C++** - Doxygen, Google C++ Style Guide
- **Go** - Go Doc Comments, Effective Go
- **Rust** - Rust Doc Comments, Cargo

### Additional Features
- **Automatic Language Detection** - Detects programming languages in your project
- **Framework Detection** - Identifies frameworks and tools used
- **Cross-Language Analysis** - Analyzes projects with multiple languages
- **Language-Specific Standards** - Applies appropriate coding standards for each language

## 🚀 How to Run

### Requirements

- Python 3.8 or higher
- OpenAI API Key (for GPT-4o)
- Git (for cloning the repository)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/Automated_Code_Review_Assistant.git
   cd Automated_Code_Review_Assistant
   ```

2. **Create virtual environment**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   # Create .env file
   echo "OPENAI_API_KEY=your_openai_api_key_here" > .env
   echo "OPENAI_MODEL_NAME=gpt-4o" >> .env
   ```

### Execution

**Run the universal code review system:**
```bash
python main_universal.py
```

**Example usage:**
```bash
# For multi-language project analysis  
python main_universal.py
# Enter project directory or press Enter for examples directory
# Choose analysis type: All languages, Specific language, or Show supported languages
```

**Legacy Java-only analysis:**
```bash
python main.py
# For Java-specific analysis (backward compatibility)
```

### Expected Output

After execution, you will find:
- `reports/MULTI_LANGUAGE_CODE_REVIEW_REPORT.md` - Multi-language project analysis report
- `reports/[LANGUAGE]_CODE_REVIEW_REPORT.md` - Language-specific analysis reports
- Console output showing the analysis progress
- Final summary with quality scores and issue counts across all languages

## 📊 Analysis Features

### Multi-Language Style Analysis (Universal Linter Agent)
- ✅ Language-specific naming conventions (camelCase, snake_case, PascalCase)
- ✅ Code formatting and indentation per language standards
- ✅ Import/Include statement organization
- ✅ Unused import detection across languages
- ✅ Language-specific style guidelines (PEP 8, Google Style, etc.)
- ✅ Cross-language consistency analysis
- ✅ Framework-specific conventions

### Multi-Language Complexity Analysis (Universal Complexity Agent)
- ✅ Language-specific cyclomatic complexity calculation
- ✅ Method/Function length analysis per language
- ✅ Nesting depth assessment
- ✅ Single Responsibility Principle violations
- ✅ Code duplication detection across languages
- ✅ Language-specific architectural patterns
- ✅ Cross-language dependency analysis
- ✅ Performance and memory management concerns

### Multi-Language Documentation Analysis (Universal Documentation Agent)
- ✅ Language-specific documentation standards (Javadoc, Docstrings, JSDoc, etc.)
- ✅ Parameter and return value documentation completeness
- ✅ API contract documentation quality
- ✅ Missing documentation identification across languages
- ✅ Cross-language documentation consistency
- ✅ Framework-specific documentation requirements

### Multi-Language Report Synthesis (Summary Agent)
- ✅ Issue prioritization (Critical/Major/Minor) across all languages
- ✅ Language-specific actionable recommendations
- ✅ Code examples for improvements per language
- ✅ Professional report formatting with language sections
- ✅ Executive summary with overall project score
- ✅ Cross-language refactoring recommendations
- ✅ Framework-specific improvement suggestions

## 📁 Project Structure

```
Universal_Code_Review_Assistant/
├── agents/                           # AI Agent definitions
│   ├── universal_linter_agent.py    # Multi-Language Style Enforcer
│   ├── universal_complexity_agent.py # Multi-Language Architectural Analyst
│   ├── universal_documentation_agent.py # Multi-Language Doc Validator
│   ├── summary_agent.py             # Review Synthesizer
│   ├── security_agent.py            # Security Analysis Expert
│   ├── performance_agent.py          # Performance Analysis Expert
│   ├── test_coverage_agent.py       # Test Coverage Analysis Expert
│   ├── dependency_agent.py          # Dependency Analysis Expert
│   └── api_design_agent.py          # API Design Analysis Expert
├── examples/                        # Sample projects
│   ├── com/example/                 # Java example project
│   │   ├── model/                   # Entity classes
│   │   ├── repository/              # Data access layer
│   │   ├── service/                 # Business logic layer
│   │   └── dto/                     # Data Transfer Objects
│   └── multi_language_example.py    # Multi-language examples
├── reports/                         # Generated reports
│   ├── COMPREHENSIVE_MULTI_LANGUAGE_CODE_REVIEW_REPORT.md # Comprehensive multi-language
│   ├── COMPREHENSIVE_[LANGUAGE]_CODE_REVIEW_REPORT.md # Comprehensive single language
│   ├── MULTI_LANGUAGE_CODE_REVIEW_REPORT.md # Basic multi-language
│   └── [LANGUAGE]_CODE_REVIEW_REPORT.md # Basic single language
├── language_detector.py             # Language detection system
├── multi_language_analyzer.py       # Multi-language project analyzer
├── coding_standards.py              # Coding standards database
├── config_universal.py              # Universal configuration
├── main_universal.py                # Universal main entry point
├── requirements.txt                 # Python dependencies
├── AGENT_SUMMARY.md                 # Agent capabilities summary
└── README.md                       # This file
```

## ⚙️ Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `OPENAI_API_KEY` | Your OpenAI API key | Required |
| `OPENAI_MODEL_NAME` | OpenAI model to use | `gpt-4o` |

### Analysis Thresholds

Edit `config.py` to customize analysis parameters:

```python
MAX_COMPLEXITY_THRESHOLD = 10      # Cyclomatic complexity limit
MIN_JAVADOC_COVERAGE = 0.8         # Minimum Javadoc coverage (80%)
AGENT_TEMPERATURE = 0.1            # AI response consistency
```

## 📋 Sample Output

The system generates comprehensive reports with:

### Executive Summary
- Overall code quality score (0-100)
- Critical issues count
- Major issues count  
- Minor issues count

### Detailed Findings
- **Critical Issues**: Must fix immediately
- **Major Issues**: Should fix soon
- **Minor Issues**: Nice to have improvements

### Recommendations
- Specific code examples
- Refactoring suggestions
- Best practice guidance
- Priority action items

## 🔧 Customization

### Adding New Analysis Rules

1. **Extend Agent Capabilities**
   ```python
   # In agents/linter_agent.py
   goal="""Your existing goals...
   - New analysis rule here"""
   ```

2. **Modify Task Descriptions**
   ```python
   # In tasks/analysis_tasks.py
   description=f"""
   Your existing analysis...
   - Additional focus area
   """
   ```

### Customizing Output Format

Edit the task functions in `tasks/analysis_tasks.py` to modify the report structure and format.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test with sample Java files
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- Built with [CrewAI](https://github.com/joaomdmoura/crewAI) framework
- Powered by OpenAI's GPT-4o model
- Inspired by clean code principles and Java best practices

---

**Happy Coding! ☕✨**