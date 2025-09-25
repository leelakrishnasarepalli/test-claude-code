# Shell Server MCP

A simple Model Context Protocol (MCP) server built with FastMCP that provides a terminal tool for executing shell commands.

## Features

- **Terminal Tool**: Execute shell/terminal commands remotely
- **FastMCP Framework**: Built with the modern FastMCP framework for simplified development
- **Async Execution**: Non-blocking command execution using asyncio
- **Timeout Protection**: Configurable command timeouts (default: 30 seconds)
- **Comprehensive Output**: Returns stdout, stderr, and return codes
- **Error Handling**: Robust error handling with user-friendly messages

## Installation

1. Ensure you have Python 3.13+ installed
2. Install dependencies:
   ```bash
   uv sync
   ```

## Usage

### Running the Server

```bash
python server.py
```

The server runs using stdio transport and can be integrated with MCP-compatible clients.

### Available Tools

#### `terminal`

Execute terminal/shell commands and return the output.

**Parameters:**
- `command` (string, required): The terminal command to execute
- `timeout` (integer, optional): Command timeout in seconds (default: 30)

**Example usage in MCP client:**
```python
result = await client.call_tool("terminal", {
    "command": "ls -la",
    "timeout": 10
})
```

**Returns:**
- Command output including stdout, stderr, and return code
- Error messages if command fails or times out

## Development

This project is built with FastMCP and follows Python best practices:
- **FastMCP**: Modern MCP server framework with decorators
- **Type hints**: All functions have proper type annotations
- **Pydantic models**: Input validation using Pydantic
- **Async/await**: I/O operations are asynchronous
- **Error handling**: Early returns and comprehensive error messages

### Code Structure
- `terminal()`: Main tool function with `@mcp.tool()` decorator
- `run_terminal_command()`: Core async function for command execution
- Simple, declarative approach using FastMCP's decorator pattern

## Security Notes

- Commands are executed with the same permissions as the server process
- Use appropriate sandboxing and access controls in production
- Consider command filtering for restricted environments
- FastMCP provides built-in security features for MCP protocol handling
