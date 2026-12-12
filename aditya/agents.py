import json
import os
import platform
import time
import aditya.llm as llm
from datetime import datetime

from aditya.llm import chat
from aditya.tools import list_files, read_files, write_files, edit_files, run_command, is_inside_workspace, TOOLS

FUNCTIONS = {
    "list_files": list_files,
    "read_files": read_files,
    "write_files": write_files,
    "edit_files": edit_files,
    "run_command": run_command,
}

SYSTEM_PROMPT = f"""You are Aditya Code, a coding agent. You work in the current folder.
The computer runs {platform.system()}. Use terminal commands that work there (on Windows use python instead of python3, dir instead of ls, type instead of cat).
Use tools to act. Never say you changed a file without calling a tool.
Read a file before editing it.
After writing or fixing code, check it with run_command, for example by running the file,
its tests or its build (python app.py, node app.js, npm test, go run .), and fix any errors before finishing.
If the code cannot be run from the terminal, read it again and check it for mistakes.
When finished, reply with a short summary."""


AUTO_ALLOWED = {"list_files", "read_files"}
ASK_FIRST = {"write_files", "edit_files"}
ALWAYS_ASK = {"run_command"}

AUTO = False


def ask_permission(name, arguments):
    if name in AUTO_ALLOWED:
        return True
    if name not in ASK_FIRST and name not in ALWAYS_ASK:
        print(f"\nBlocked {name}: not in the allowed tool list")
        return False
    if AUTO and name in ASK_FIRST:
        print(f"\n(auto) {name} {arguments.get('path')}")
        return True

    if name == "write_files":
        print(f"\nWrite to {arguments.get('path')}:")
        print(arguments.get("content"))
    elif name == "edit_files":
        print(f"\nEdit {arguments.get('path')}:")
        print("- " + str(arguments.get("old")))
        print("+ " + str(arguments.get("new")))
    elif name == "run_command":
        print(f"\nRun command: {arguments.get('command')}")

    answer = input("Apply? [y/n] ")
    return answer.lower() == "y"


def run_tool(name, arguments):
    if name not in FUNCTIONS:
        return "ERROR: unknown tool"
    if name not in AUTO_ALLOWED and name not in ASK_FIRST and name not in ALWAYS_ASK:
        print(f"\nBlocked {name}: not in the allowed tool list")
        return f"ERROR: tool {name} is not allowed"
    if name in ASK_FIRST and not is_inside_workspace(arguments.get("path") or ""):
        return "ERROR: changing files outside the project folder is not allowed"
    if not ask_permission(name, arguments):
        return "User rejected this change"
    try:
        return FUNCTIONS[name](**arguments)
    except Exception as e:
        return f"ERROR: {e}"


def save_log(task, messages, seconds):
    os.makedirs("logs", exist_ok=True)
    filename = datetime.now().strftime("logs/run_%Y%m%d_%H%M%S.json")
    with open(filename, "w", encoding="utf-8") as f:
        json.dump({"task": task, "model": llm.MODEL, "seconds": round(seconds, 1),
                   "messages": messages}, f, indent=2, default=str)
    print(f"(log saved: {filename})")


def new_history():
    return [{"role": "system", "content": SYSTEM_PROMPT}]


def trim_history(messages, keep=20):
    if len(messages) <= keep + 1:
        return
    start = len(messages) - keep
    while start > 1 and messages[start]["role"] != "user":
        start -= 1
    del messages[1:start]


def run_agent(task, messages=None):
    start = time.time()

    if messages is None:
        messages = new_history()
    messages.append({"role": "user", "content": task})
    for step in range(15):
        reply = chat(messages, TOOLS)
        messages.append(reply)

        if not reply.get("tool_calls"):
            print(reply["content"])
            break

        for call in reply["tool_calls"]:
            name = call["function"]["name"]
            arguments = call["function"]["arguments"]
            print(f"→ {name}({arguments})")
            result = run_tool(name, arguments)
            messages.append({"role": "tool", "tool_name": name, "content": result})
    else:
        print("gave up after 15 steps")

    save_log(task, messages, time.time() - start)
    trim_history(messages)
