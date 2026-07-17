"""
Application Configuration

Loads environment variables from the .env file.
"""

import os

from dotenv import load_dotenv

# Load .env file
load_dotenv()


# ==========================================================
# LLM Configuration
# ==========================================================

LLM_PROVIDER = os.getenv("LLM_PROVIDER", "groq")

MODEL_ID = os.getenv(
    "MODEL_ID",
    "llama-3.1-8b-instant"
)

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

AWS_REGION = os.getenv(
    "AWS_REGION",
    "us-east-1"
)


# ==========================================================
# PostgreSQL
# ==========================================================

DATABASE_URL = os.getenv("DATABASE_URL")


# ==========================================================
# Logging
# ==========================================================

LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")


# ==========================================================
# MCP
# ==========================================================

ATLASSIAN_MCP_URL = os.getenv("JIRA_MCP_SERVER")