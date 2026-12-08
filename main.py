"""Write the one-shot TypeScript prompt formula to /output/entry.txt."""

import os

# The formula itself: a short, imperative brief a developer can paste
# to a coding agent before a sprint and get a clean app back.
# The placeholder keeps it reusable: swap in any app, the rules stay put.
FORMULA = (
    "You are a senior TypeScript engineer. Build [APP] in one pass: "
    "strict mode on, no any, no ts-ignore, no unchecked casts. "
    "Handle every error explicitly and never swallow a failure. "
    "Write a test for each public function and keep the suite green. "
    "Run the build and the linter until both pass clean, then paste the "
    "passing output as proof. Nothing ships until every check is green."
)

MAX_CHARS = 1000


def build_entry() -> str:
    """Return the formula, refusing to emit anything over the limit."""
    text = FORMULA.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"formula is {len(text)} chars, limit is {MAX_CHARS}")
    return text


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry = build_entry()
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(entry + "\n")
    print(f"wrote {len(entry)} chars to {out_dir}/entry.txt")


if __name__ == "__main__":
    main()
