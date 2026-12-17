import os

ENTRY = "I don't die at the finale, I resign: fourteen devices, your 4K movie, and a cousin torrenting through my one blinking light like it's a toll road I never agreed to pave."

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
