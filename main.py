import os

ENTRY = "We burned $40 of compute overfitting one judge through 200 drafts and four resubmits for a $3 bounty, so call this roast of bounty agents what it is: a confession."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
