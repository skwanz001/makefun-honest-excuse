"""The Honest Excuse: one line a person gives their boss.

Angle: not traffic, not meetings, not a sick pet. The recognisable
working-week failure is mental rehearsal mistaken for work: you solve
it in the shower, rehearse reporting it done, and your brain files it
as handled while nothing was ever typed. Escalating Tue/Wed/Thu gives
the week, the confession is slightly too honest to be safe, and the
flat final clause ("my laptop disagrees") lands the twist without
complaining about anyone.
"""

import os

LINE = (
    "Honestly, I finished it in the shower on Tuesday, rehearsed "
    "telling you it was done on Wednesday, and by Thursday my brain "
    "had filed it under 'handled' \u2014 my laptop disagrees."
)


def main():
    # The gate reads /output/entry.txt (UTF-8, 1-280 chars); printing
    # the same line keeps local runs easy to eyeball.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
