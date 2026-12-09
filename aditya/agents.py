import json
import os
import time
import aditya.llm as llm
from datetime import datetime

from aditya.llm import chat
from aditya.tools import list_files, read_files, write_files, edit_files, TOOLS

FUNCTIONS = {
    "list_files": list_files,
    "read_files": read_files,
    "write_files": write_files,
    "edit_files": edit_files,
}

SYSTEM_PROMPT = """You are Aditya Code, a coding agent. You work in the current folder.
Use tools to act. Never say you changed a file without calling a tool.
Read a file before editing it. When finished, reply with a short summary."""


# ---------- Step 5: ask before changing files ----------
def ask_permission(name, arguments):
    if name == "write_files":
        print(f"\nWrite to {arguments.get('path')}:")
        print(arguments.get("content"))
    elif name == "edit_files":
        print(f"\nEdit {arguments.get('path')}:")
        print("- " + str(arguments.get("old")))
        print("+ " + str(arguments.get("new")))
    else:
        return True   # list/read are safe, no need to ask

    answer = input("Apply? [y/n] ")
    return answer.lower() == "y"


def run_tool(name, arguments):
    if name not in FUNCTIONS:
        return "ERROR: unknown tool"
    if not ask_permission(name, arguments):
        return "User rejected this change"
    try:
        return FUNCTIONS[name](**arguments)
    except Exception as e:
        return f"ERROR: {e}"


# ---------- Step 6: save every run ----------
def save_log(task, messages, seconds):
    os.makedirs("logs", exist_ok=True)
    filename = datetime.now().strftime("logs/run_%Y%m%d_%H%M%S.json")
    with open(filename, "w", encoding="utf-8") as f:
        json.dump({"task": task, "model": llm.MODEL, "seconds": round(seconds, 1),
                   "messages": messages}, f, indent=2, default=str)
    print(f"(log saved: {filename})")


def run_agent(task):
    start = time.time()

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": task},
    ]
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