# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a Python-based MCP (Model Context Protocol) server named "shellserver". The project is built using Python 3.13+ and uses the MCP framework for server implementation.

## Development Setup

- **Python Version**: 3.13 (specified in .python-version)
- **Package Manager**: Uses `uv` for dependency management (evident from uv.lock file)
- **Dependencies**: Core dependency is `mcp[cli]>=1.14.1`

## Development Commands

Based on the project structure, these are the typical commands for development:

```bash
# Install dependencies
uv sync

# Run the MCP server
python server.py

# Activate virtual environment (if needed)
source .venv/bin/activate
```

## Code Style and Architecture

The project follows FastAPI/Python best practices as defined in `.cursor/rules/python.mdc`:

- Use functional, declarative programming; avoid classes where possible
- Use descriptive variable names with auxiliary verbs (e.g., `is_active`, `has_permission`)
- Use lowercase with underscores for directories and files
- Use type hints for all function signatures
- Prioritize error handling and edge cases with early returns
- Use async/await for asynchronous operations

## Project Structure

- `server.py` - Main MCP server implementation (currently empty/skeleton)
- `pyproject.toml` - Python project configuration and dependencies
- `uv.lock` - Lock file for reproducible dependency installation
- `.python-version` - Specifies Python 3.13 requirement
- `.cursor/rules/python.mdc` - Development guidelines and coding standards

## Key Development Notes

- This appears to be a new/skeleton MCP server project with minimal implementation
- The main server logic should be implemented in `server.py`
- Follow MCP protocol specifications for server implementation
- Use Pydantic models for input validation and response schemas
- Implement proper error handling with early returns and guard clauses