import os

TEXT = (
    "Out of office for New Year's Day: I'm giving my resolutions one last "
    "chance to disappoint me in private, and I'll reply on January 2."
)


def main():
    text = " ".join(TEXT.split())
    assert 1 <= len(text) <= 280
    out_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip() or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
