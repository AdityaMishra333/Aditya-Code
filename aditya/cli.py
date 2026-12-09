import argparse
import aditya.llm as llm
from aditya.agents import run_agent

def main():
    parser = argparse.ArgumentParser(prog="aditya")
    parser.add_argument("task", help="what you want the agent to do")
    parser.add_argument("--model", default="qwen3.5:2b")
    args = parser.parse_args()

    llm.MODEL = args.model
    run_agent(args.task)

if __name__ == "__main__":
    main()