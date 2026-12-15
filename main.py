"""Write the alarm clock's 5 A.M. text to the entry output file."""

import os

LINE = "Good morning! It's your alarm clock — yesterday-you ordered this 5 A.M. ambush, and I'm delighted to deliver."

def main():
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
