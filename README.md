# ☕ Automated Java Project Code Review Assistant

A sophisticated Multi-Agent System built with CrewAI that automatically analyzes entire Java projects for quality metrics, style violations, complexity issues, and documentation coverage. The system provides comprehensive project-wide code reviews with cross-file consistency analysis and architectural insights.

## 📋 Problem Statement

Code reviews are essential for maintaining software quality, but they can be time-consuming and inconsistent when done manually. This project addresses the challenge of providing comprehensive, consistent, and professional code reviews for Java applications. The system automates the tedious aspects of code review while ensuring that critical quality metrics are analyzed systematically, helping development teams maintain high code standards and catch issues early in the development process.

## 🛠️ Tech Stack

- **Programming Language**: Python 3.8+
- **Framework**: CrewAI (Multi-Agent System framework)
- **LLM**: OpenAI GPT-4o
- **Additional Libraries**: LangChain, Pydantic, python-dotenv

## 🤖 Multi-Agent System Design

### The Crew (Agents)

**Linter Agent - Style & Convention Enforcer**
- **Role**: Analyzes Java code for style violations and formatting issues
- **Goal**: Ensure code follows Java coding standards and best practices
- **Backstory**: An experienced Java developer with 5+ years of backend development experience, passionate about clean, readable code

**Complexity Agent - Architectural Analyst**
- **Role**: Measures function complexity and architectural issues
- **Goal**: Identify methods that violate clean code principles and need refactoring
- **Backstory**: A senior Java architect with extensive experience in enterprise backend development, expert in SOLID principles

**Documentation Agent - Javadoc Validator**
- **Role**: Ensures comprehensive Javadoc coverage and quality
- **Goal**: Validate API documentation completeness and clarity
- **Backstory**: A technical writer and Java developer with expertise in API design and documentation

**Summary Agent - Review Report Synthesizer**
- **Role**: Compiles findings into a comprehensive, prioritized report
- **Goal**: Create actionable, professional code review reports
- **Backstory**: A senior Java team lead with extensive code review experience, expert at synthesizing technical feedback

### The Process (Tasks & Workflow)

**Project Analysis Mode:**
- **T1: Project Style Check** (Linter Agent) - Analyzes style consistency across all files
- **T2: Project Complexity Analysis** (Complexity Agent) - Evaluates architecture and cross-file complexity
- **T3: Project Documentation Validation** (Documentation Agent) - Checks documentation coverage across project
- **T4: Project Review Synthesis** (Summary Agent) - Creates comprehensive project-wide report

**Workflow Process:**
```
Java Code/Project Input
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
   CODE_REVIEW_REPORT.md / PROJECT_CODE_REVIEW_REPORT.md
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

**Run the project analysis system:**
```bash
python main.py
```

**Example usage:**
```bash
# For project analysis  
python main.py
# Enter project directory or press Enter for examples directory
```

### Expected Output

After execution, you will find:
- `reports/PROJECT_CODE_REVIEW_REPORT.md` - Project analysis report
- Console output showing the analysis progress
- Final summary with quality scores and issue counts

## 📊 Analysis Features

### Style Analysis (Linter Agent)
- ✅ Naming convention compliance (camelCase vs PascalCase)
- ✅ Code formatting and indentation
- ✅ Unused import detection
- ✅ Final variable usage recommendations
- ✅ Brace style consistency
- ✅ Cross-file naming consistency (Project mode)

### Complexity Analysis (Complexity Agent)
- ✅ Cyclomatic complexity calculation
- ✅ Method length analysis
- ✅ Nesting depth assessment
- ✅ Single Responsibility Principle violations
- ✅ Code duplication detection
- ✅ Project architecture assessment (Project mode)
- ✅ Package dependency analysis (Project mode)

### Documentation Analysis (Documentation Agent)
- ✅ Javadoc coverage percentage
- ✅ @param and @return tag completeness
- ✅ API contract documentation quality
- ✅ Missing documentation identification
- ✅ Cross-file documentation consistency (Project mode)
- ✅ Package-level documentation gaps (Project mode)

### Report Synthesis (Summary Agent)
- ✅ Issue prioritization (Critical/Major/Minor)
- ✅ Actionable recommendations
- ✅ Code examples for improvements
- ✅ Professional report formatting
- ✅ Executive summary with overall score
- ✅ Project-wide refactoring recommendations (Project mode)

## 📁 Project Structure

```
Automated_Code_Review_Assistant/
├── agents/                           # AI Agent definitions
│   ├── linter_agent.py              # Style & Convention Enforcer
│   ├── complexity_agent.py           # Architectural Analyst
│   ├── documentation_agent.py        # Javadoc Validator
│   └── summary_agent.py             # Review Synthesizer
├── tasks/                           # Task definitions
│   └── analysis_tasks.py            # Single file & project tasks
├── examples/                        # Sample Java project
│   └── com/example/                 # Structured Java package
│       ├── model/                   # Entity classes
│       ├── repository/              # Data access layer
│       ├── service/                 # Business logic layer
│       └── dto/                     # Data Transfer Objects
├── reports/                         # Generated reports
│   ├── CODE_REVIEW_REPORT.md       # Single file analysis
│   └── PROJECT_CODE_REVIEW_REPORT.md # Project analysis
├── project_analyzer.py              # Project structure analysis
├── config.py                       # Configuration settings
├── main.py                         # Enhanced main entry point
├── requirements.txt                 # Python dependencies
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