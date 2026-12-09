"""Wi-Fi Password Punchline Sprint: one line of comedy about Wi-Fi passwords.

The line: the password got so long the router itself now asks its owner
for it -- a role reversal in one breath, retellable without any setup.
"""

import os

LINE = "Our Wi-Fi password is so long the router asks me for it now."

# The gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters.
assert 1 <= len(LINE) <= 140, "line breaks the 140-character gate"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
