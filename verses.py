"""The replayed song and the moment that keeps it on loop."""

SONG = "Holocene by Bon Iver"
SEASON = "looped three winters on night buses"
MOMENT = "I wait for the hush before 'and at once I knew I was not magnificent,'"
REASON = "then replay it to hear that smallness turn kind"


def build_line() -> str:
    return f"{SONG}, {SEASON}: {MOMENT} {REASON}."
