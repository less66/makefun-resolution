"""Resolution I Already Broke — a make.fun one-line entry.

The confession: a no-sugar-after-9 resolution that lasted four minutes.
"""

import os

LINE = (
    "My resolution was no sugar after 9 p.m.; at 9:04 I was eating "
    "frosting straight from the tub with a chopstick."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
