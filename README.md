# Aditya Code

An agent harness like Claude Code that runs on local LLMs through Ollama. Open a terminal in any folder, type `aditya` and tell it what to build or fix in plain English. It reads, writes and edits files in that folder and can run commands to test its own code. Built for small models on normal laptops without a GPU.

## Requirements

Python 3.10 or above
Ollama (latest version) from ollama.com
Git

No GPU is needed. It has been tested on a 16 GB RAM laptop with a Ryzen 5 processor and integrated graphics, and on an 8 GB RAM laptop without a GPU, using 1.5 to 2 billion parameter models.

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

The default model is lfm3:1.7b, which is fast on low end laptops. To use another model, pass it when starting. Any Ollama model with tool support works.

```
aditya --model qwen3.5:2b
```

To change the default model permanently, edit aditya/changeModel.py.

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

## Aim

AI coding agents like Claude Code are changing how software is built, but most of them need a paid subscription or powerful hardware. Many students and developers cannot afford either. Aditya Code exists so that anyone with a normal laptop, even one with little RAM and no GPU, can still use an agentic coding assistant for free, fully offline, on small local models. It is built for social welfare, not for profit, which is why it will always stay free and cannot be sold.
