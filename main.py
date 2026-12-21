"""Text From Dad entry for the make.fun bounty.

A dad texts his son a secret in full caps, realises his wife is
typing in the same thread, and panics about deleting the wrong
thing. Three beats: the mailbox, her typing, delete a wife.
"""

import os

ENTRY = (
    "SON DO NOT TELL YOUR MOTHER I BACKED HER CAR INTO THE "
    "MAILBOX AGAIN. WAIT WHY IS SHE TYPING. HOW DO I DELETE "
    "A WIFE. DAD"
)


def main() -> None:
    assert len(ENTRY) == 120, f"entry is {len(ENTRY)} characters, want 120"
    assert 1 <= len(ENTRY) <= 160, "entry must fit the 160 character cap"
    assert "\n" not in ENTRY, "one text, one line"
    assert ENTRY == ENTRY.upper(), "dad types in full caps"
    assert "MAILBOX AGAIN" in ENTRY, "beat one: the secret damage"
    assert "WHY IS SHE TYPING" in ENTRY, "beat two: the victim is in the thread"
    assert "DELETE A WIFE" in ENTRY, "beat three: panic deletes a person"
    assert ENTRY.endswith("DAD"), "sign-off stays last"

    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(ENTRY)


if __name__ == "__main__":
    main()
