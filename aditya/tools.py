import os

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
    if path:
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
            return "file written"
    else:
        return "nothing found"

def edit_files(path, old, new) -> str:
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
]
