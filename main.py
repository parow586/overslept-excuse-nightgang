"""Collective bargaining, conducted entirely under a blanket."""

import os

NEGOTIATION = (
    "I set three alarms; my blanket formed a union,",
    "negotiated one snooze, and somehow won the whole morning.",
)


def ratify() -> str:
    # Three alarms attended; the blanket brought a quorum of one.
    return " ".join(NEGOTIATION)


def main() -> None:
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(target_dir, exist_ok=True)
    verdict = ratify()
    with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(verdict + "\n")
    print(verdict)


main()
