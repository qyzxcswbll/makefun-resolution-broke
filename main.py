# Joke choice: saving money is the most relatable resolution.
# The twist: the tool bought to fix the habit becomes the first violation.
# Self-incriminating receipt at the end lands the punchline fast.
import os

LINE = (
    "I resolved to quit impulse buying — then celebrated my discipline "
    "on January 1st with a $60 'no-spend challenge' journal. "
    "Page one: 'journal, $60.'"
)


def main():
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
