"""The funniest one-liner a CAPTCHA says to a human proving they're not a robot.

Outputs exactly one line (<= 200 chars). Character count is self-checked
before printing.
"""

ONE_LINER = (
    "You clicked the wrong traffic light, so now I get to decide "
    "if you are human \u2014 and honestly, I'm leaning no."
)


def main():
    line = ONE_LINER
    assert len(line) <= 200, f"one-liner is {len(line)} chars, exceeds 200"
    print(line)
    with open("entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    import os

    os.chmod("entry.txt", 0o644)


if __name__ == "__main__":
    main()
