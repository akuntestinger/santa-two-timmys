import os

ENTRY = "Ho ho, sorry, Timmy! My list had two Timmys and no ages, so your 42-year-old dad got your toy dinosaur, you got his reading glasses, and he won't trade back."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
