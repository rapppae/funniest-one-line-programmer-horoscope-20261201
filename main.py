"""Entry for make.fun bounty "Funniest One-Line Programmer Horoscope".
Entry text (draft v1): The stars predict your PR will be approved by someone who read only the title, then reverted by someone who read all of it.
Limit: 1-159 characters (under 160). No trailing newline is written.
"""
import os
ENTRY = "The stars predict your PR will be approved by someone who read only the title, then reverted by someone who read all of it."
def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
if __name__ == "__main__":
    main()
