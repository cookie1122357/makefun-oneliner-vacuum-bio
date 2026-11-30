import os

# One-line entry: a robot vacuum's dating-app bio (max 160 chars per kit).
LINE = "I clean up nice, I always come back when called, and yes — I will get stuck under your couch and pretend it was intentional."

def main():
    text = LINE.strip()
    if not text or len(text) > 160:
        raise ValueError("entry must be 1-160 characters, got %d" % len(text))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
