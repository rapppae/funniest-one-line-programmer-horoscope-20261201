"""Entry for make.fun bounty "Funniest One-Line Programmer Horoscope".
Entry text (revised v2): Your horoscope: today a teammate merges your PR without reading it, and git blame will carry your name into the next decade.
Limit: 1-159 characters (under 160). No trailing newline is written.
"""
import os
ENTRY = "Your horoscope: today a teammate merges your PR without reading it, and git blame will carry your name into the next decade."
def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
if __name__ == "__main__":
    main()
