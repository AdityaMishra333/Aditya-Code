import argparse
import aditya.llm as llm
import aditya.agents as agents

def main():
    parser = argparse.ArgumentParser(prog="aditya")
    parser.add_argument("task", nargs="*", help="what you want the agent to do")
    parser.add_argument("--model", default=llm.MODEL)
    args = parser.parse_args()

    llm.MODEL = args.model

    task = " ".join(args.task)
    if task:
        agents.run_agent(task)
        return

    history = agents.new_history()

    print(f"Aditya Code ({llm.MODEL}). Type /auto, /clear or /exit")
    while True:
        task = input("\n> ").strip()
        if task in ["/exit", "exit"]:
            break
        if task == "/clear":
            history = agents.new_history()
            print("Memory cleared")
            continue
        if task == "/auto":
            agents.AUTO = not agents.AUTO
            if agents.AUTO:
                print("Auto mode ON: file changes in this folder will not ask. Commands still ask.")
            else:
                print("Auto mode OFF: I will ask before every change")
            continue
        if task:
            agents.run_agent(task, history)

if __name__ == "__main__":
    main()
