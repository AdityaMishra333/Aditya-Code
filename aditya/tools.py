import os
import subprocess


def is_inside_workspace(path) -> bool:
    root = os.path.normcase(os.path.realpath(os.getcwd()))
    target = os.path.normcase(os.path.realpath(path))
    try:
        return os.path.commonpath([root, target]) == root
    except ValueError:
        return False


def list_files(path) -> str:
    if os.path.exists(path):
        return "\n".join(os.listdir(path))
    else:
        return "nothing found"

def read_files(path) -> str:
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
            return content
    else:
        return "nothing found"

def write_files(path, content) -> str:
    if path and not is_inside_workspace(path):
        return "ERROR: writing outside the project folder is not allowed"
    if path:
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
            return "file written"
    else:
        return "nothing found"

def edit_files(path, old, new) -> str:
    if not is_inside_workspace(path):
        return "ERROR: editing outside the project folder is not allowed"
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        if old in content:
            content = content.replace(old, new)
            with open(path, "w", encoding="utf-8") as f:
                f.write(content)
            return "file edited"
        else:
            return "old text not found"
    else:
        return "nothing found"

def run_command(command) -> str:
    try:
        r = subprocess.run(command, shell=True, capture_output=True, text=True,
                           timeout=60, stdin=subprocess.DEVNULL)
        output = (r.stdout + r.stderr).strip()
        if output:
            return output[-3000:]
        else:
            return "command finished with no output"
    except subprocess.TimeoutExpired:
        return "ERROR: command took longer than 60 seconds and was stopped"


TOOLS = [
    {
    "type": "function",
    "function": {
        "name": "read_files",
        "description": "Read a file and return its content",
        "parameters": {
            "type": "object",
            "properties": {
                "path": {"type": "string", "description": "file path"}
            },
            "required": ["path"]
        }
    }
},
    {
    "type": "function",
    "function": {
        "name": "write_files",
        "description": "Create a new file or overwrite a file with content",
        "parameters": {
            "type": "object",
            "properties": {
                "path": {"type": "string", "description": "file path"},
                "content": {"type": "string", "description": "full text to write in the file"}
            },
            "required": ["path", "content"]
        }
    }
},
    {
    "type": "function",
    "function": {
        "name": "edit_files",
        "description": "Replace exact old text with new text in a file",
        "parameters": {
            "type": "object",
            "properties": {
                "path": {"type": "string", "description": "file path"},
                "old": {"type": "string", "description": "exact text to find in the file"},
                "new": {"type": "string", "description": "text to replace it with"}
            },
            "required": ["path", "old", "new"]
        }
    }
},
    {
    "type": "function",
    "function": {
        "name": "list_files",
        "description": "lists files available in current working directory",
        "parameters": {
            "type": "object",
            "properties": {
                "path": {"type": "string", "description": "file path"}
            },
            "required": ["path"]
        }
    }
}
,
    {
    "type": "function",
    "function": {
        "name": "run_command",
        "description": "Run a terminal command, for example python app.py or npm test, and return its output",
        "parameters": {
            "type": "object",
            "properties": {
                "command": {"type": "string", "description": "the command to run"}
            },
            "required": ["command"]
        }
    }
}
]
