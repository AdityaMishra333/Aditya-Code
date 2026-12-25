# Aditya Code

An agent harness like Claude Code that runs on local LLMs through Ollama. Open a terminal in any folder, type `aditya` and tell it what to build or fix in plain English. It reads, writes and edits files in that folder and can run commands to test its own code. Built for small models on normal laptops without a GPU.

## Requirements

Python 3.10 or above
Ollama (latest version) from ollama.com
Git

## Install

Pull the default model

```
ollama pull lfm3:1.7b
```

Install pipx once, then close and reopen the terminal

```
python -m pip install --user pipx
python -m pipx ensurepath
```

Install Aditya Code globally

```
pipx install git+https://github.com/AdityaMishra333/Aditya-Code.git
```

Now `aditya` works in every terminal and every folder. No venv and no project folder needed.

## Usage

Open a terminal in the folder you want to work in and run

```
aditya
```

Then type tasks in plain English, one after another. It remembers earlier tasks in the same session.

```
> create hello.py that prints hello world
> now make it ask for my name first
```

Commands inside a session

```
/auto    file changes in this folder stop asking for permission, commands still ask
/clear   forget the session and start fresh
/exit    quit
```

For a single task without opening a session

```
aditya create hello.py that prints hello world
```

To use another model, pass it when starting. Any Ollama model with tool support works. lfm3:1.7b is a faster option on low end laptops.

```
aditya --model qwen3.5:2b
```

Before writing or editing a file or running a command it shows what it will do and asks y or n. It cannot write outside the folder you started it in. Every session is saved in a logs folder inside that folder.

## Update or remove

```
pipx upgrade aditya-code
pipx uninstall aditya-code
```

## Roadmap

Next features planned

- Codebase RAG so small models can answer questions about big projects that do not fit in their context, with file and line citations
- Eval runner with a fixed set of coding tasks that scores every version and model, so each change is measured
- Self check after every task, the agent runs the code and confirms the result before saying done
- Search tools to find files and text across a project
- /model command to switch models inside a session
- Cloud model support through OpenRouter and NVIDIA NIM next to local Ollama
- Simple web interface next to the terminal

## License

Free for personal and non commercial use under PolyForm Noncommercial 1.0.0. Selling is not allowed. If you use it in your project give credit as

Based on Aditya Code by Aditya Mishra, github.com/AdityaMishra333/Aditya-Code
