import os

# Final wording: one commute mishap, punchline saved for the last word.
LINE = "Sorry I'm late — our bus driver stopped for 6 minutes to argue with the GPS about a left turn, and the GPS won."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
