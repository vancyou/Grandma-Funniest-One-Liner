"""Write exactly one grandma text to /output/entry.txt.

The line is a single message a grandma would send, at most 120 characters.
"""
import os


LINE = (
    "Sweetheart, I don't need a hearing aid; "
    "I just stopped listening to your grandfather in 1987."
)


def main():
    # Gate conditions: UTF-8 text of 1 to 120 characters, not only
    # whitespace, on a single line with no trailing newline.
    assert 1 <= len(LINE) <= 120
    assert LINE.strip() == LINE and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back and confirm the bytes on disk are exactly the line:
    # the grader reads entry.txt, so a silent write error must fail loudly.
    with open("/output/entry.txt", "rb") as f:
        assert f.read() == LINE.encode("utf-8")


if __name__ == "__main__":
    main()
