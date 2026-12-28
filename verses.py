"""The replayed song and the moment that keeps it on loop."""

SONG = "Holocene by Bon Iver"
SEASON = "looped three winters on night buses, one earbud in"
MOMENT = "I wait for the hush before 'and at once I knew I was not magnificent,'"
REASON = "then replay it to hear that smallness turn kind"

FRAGMENTS = (SONG, SEASON, MOMENT, REASON)


def build_line() -> str:
    for fragment in FRAGMENTS:
        if not fragment.strip():
            raise ValueError("entry fragments must be non-blank")
    line = f"{SONG}, {SEASON}: {MOMENT} {REASON}."
    return " ".join(line.split())
