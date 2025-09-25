import asyncio
import os
import signal
import sys
from pathlib import Path
from typing import Any

from fastmcp import FastMCP
from pydantic import BaseModel, Field


class TerminalCommand(BaseModel):
    command: str = Field(description="The terminal command to execute")
    timeout: int = Field(default=30, description="Command timeout in seconds")


async def run_terminal_command(command: str, timeout: int = 30) -> dict[str, Any]:
    if not command.strip():
        return {"success": False, "error": "Command cannot be empty"}

    process = None
    try:
        process = await asyncio.create_subprocess_shell(
            command,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.STDOUT if sys.platform == "win32" else asyncio.subprocess.PIPE,
            preexec_fn=None if sys.platform == "win32" else lambda: signal.signal(signal.SIGPIPE, signal.SIG_DFL)
        )

        stdout, stderr = await asyncio.wait_for(
            process.communicate(), timeout=timeout
        )

        stdout_text = stdout.decode("utf-8", errors="replace") if stdout else ""
        stderr_text = stderr.decode("utf-8", errors="replace") if stderr else ""

        return {
            "success": True,
            "stdout": stdout_text,
            "stderr": stderr_text,
            "return_code": process.returncode,
        }

    except asyncio.TimeoutError:
        if process and process.returncode is None:
            try:
                process.terminate()
                await asyncio.wait_for(process.wait(), timeout=5.0)
            except asyncio.TimeoutError:
                if process.returncode is None:
                    process.kill()
                    await process.wait()
        return {"success": False, "error": f"Command timed out after {timeout} seconds"}

    except asyncio.CancelledError:
        if process and process.returncode is None:
            try:
                process.terminate()
                await asyncio.wait_for(process.wait(), timeout=2.0)
            except asyncio.TimeoutError:
                process.kill()
                await process.wait()
        return {"success": False, "error": "Command was cancelled"}

    except Exception as e:
        if process and process.returncode is None:
            try:
                process.terminate()
                await process.wait()
            except Exception:
                pass
        return {"success": False, "error": f"Failed to execute command: {str(e)}"}


mcp = FastMCP("ShellServer")


def get_desktop_path() -> Path:
    """Get the user's desktop directory path."""
    return Path.home() / "Desktop"


@mcp.resource("file://mcpreadme")
async def get_mcpreadme() -> str:
    """Read and return the content of mcpreadme.md from the desktop directory."""
    desktop_path = get_desktop_path()
    readme_path = desktop_path / "mcpreadme.md"

    if not readme_path.exists():
        return f"Error: mcpreadme.md not found at {readme_path}"

    try:
        with open(readme_path, "r", encoding="utf-8") as file:
            content = file.read()
        return content
    except Exception as e:
        return f"Error reading mcpreadme.md: {str(e)}"


@mcp.tool()
async def terminal(command: str, timeout: int = 30) -> str:
    """Execute terminal/shell commands and return the output.

    Args:
        command: The terminal command to execute
        timeout: Command timeout in seconds (default: 30)

    Returns:
        Command output including stdout, stderr, and return code
    """
    if not command.strip():
        return "Error: Command cannot be empty"

    result = await run_terminal_command(command, timeout)

    if result["success"]:
        output_text = f"Command: {command}\n"
        output_text += f"Return Code: {result['return_code']}\n\n"

        if result["stdout"]:
            output_text += f"STDOUT:\n{result['stdout']}\n"

        if result["stderr"]:
            output_text += f"STDERR:\n{result['stderr']}\n"

        return output_text
    else:
        return f"Command failed: {command}\nError: {result['error']}"


if __name__ == "__main__":
    mcp.run()