# Aditya Code

An agent harness like Claude Code that runs on local LLMs through Ollama. It reads, writes and edits files in the folder you run it from. Built for small models on normal laptops without a GPU.

## Requirements

Python 3.10 or above
Ollama
Git

## Setup

Install Ollama from ollama.com and pull the recommended model

```
ollama pull lfm3:1.7b
```

Clone the project and install it

```
git clone https://github.com/AdityaMishra333/Aditya-Code.git
cd Aditya-Code
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -e .
```

On Linux or Mac activate the venv with `source .venv/bin/activate`

## Usage

Activate the venv, open the folder you want to work in and run

```
aditya "create hello.py that prints hello world"
```

To use another model for one task

```
aditya "fix the bug in app.py" --model qwen3:4b
```

To change the default model edit `aditya/changeModel.py`. Any Ollama model with tool support works.

Before writing or editing a file it shows the change and asks y or n. Every run is saved in the logs folder.

## License

Free for personal and non commercial use under PolyForm Noncommercial 1.0.0. Selling is not allowed. If you use it in your project give credit as

Based on Aditya Code by Aditya Mishra, github.com/AdityaMishra333/Aditya-Code
