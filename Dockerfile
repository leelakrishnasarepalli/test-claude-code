# Use Python 3.13 slim image as base
FROM python:3.13-slim

# Install uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /usr/local/bin/

# Set working directory
WORKDIR /app

# Copy uv configuration files
COPY uv.lock pyproject.toml ./

# Install dependencies
RUN uv sync --frozen --no-cache

# Copy application code
COPY server.py ./

# Expose port if needed (optional - MCP servers typically use stdio)
# EXPOSE 8000

# Set the command to run the server using uv
CMD ["uv", "run", "server.py"]