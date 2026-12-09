import os

SENTENCE = "Put a visible streak progress bar on every AgentQuest profile, so one missed check-in breaks the chain and daily check-ins become the way to keep your badge alive."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print("/output/entry.txt")

if __name__ == "__main__":
    main()
