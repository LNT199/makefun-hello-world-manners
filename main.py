import os

ENTRY = "Your agent gave Hello World a 400-line config: one line to say hello, 399 to ask after its mother, its health, and whether it has eaten."


def output_path():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if target.endswith(".txt"):
        return target
    return os.path.join(target, "entry.txt")


def main():
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"Characters: {len(ENTRY)}")
    print(f"Words: {len(ENTRY.split())}")


if __name__ == "__main__":
    main()
