"""
Configuration settings for the Automated Java Code Review Assistant
"""
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# OpenAI Configuration
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL_NAME = os.getenv("OPENAI_MODEL_NAME", "gpt-4o")

# Agent Configuration
AGENT_TEMPERATURE = 0.1  # Low temperature for consistent, focused analysis
AGENT_MAX_ITERATIONS = 3

# Output Configuration
OUTPUT_DIR = "reports"
REPORT_FILENAME = "CODE_REVIEW_REPORT.md"

# Java Code Analysis Settings
MAX_COMPLEXITY_THRESHOLD = 10  # Cyclomatic complexity threshold
MIN_JAVADOC_COVERAGE = 0.8  # Minimum percentage of public methods with Javadoc

