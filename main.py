# Funniest One-Line Excuse for Being Late (make.fun, max 200 characters)
# makefun anchor round 34701063
#
# One line only. The joke: a traffic excuse, but the traffic is a single
# tortoise, and the delay is framed as a matter of law and conscience.

import os

# Revised punchline: "legally, emotionally" escalates the excuse from a
# traffic report into a principled stand, which lands harder and repeats
# better than the honking version.
EXCUSE = (
    "Sorry I'm late \u2014 I got stuck behind a tortoise in a tiny "
    "'slow vehicle' vest, and legally, emotionally, it had the right of way."
)


def main() -> None:
    line = EXCUSE.strip()
    assert "\n" not in line, "excuse must be one line"
    assert 1 <= len(line) <= 200, f"excuse is {len(line)} characters, limit is 200"

    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except OSError:
        # Local run outside the grader sandbox: /output may not be writable.
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line + "\n")

    print(line)


if __name__ == "__main__":
    main()
