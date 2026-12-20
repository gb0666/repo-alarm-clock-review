import os

# One-line alarm clock review, within the 140-char cap.
ENTRY = "5 stars: it screams at 5 a.m. like I owe it money, lets me snooze nine times, then acts shocked that I'm late."

def main():
    assert "\n" not in ENTRY and 0 < len(ENTRY) < 140
    assert ENTRY.strip() == ENTRY
    assert ENTRY.count("snooze") == 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
