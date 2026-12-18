"""Pager duty, compressed: exactly three words of alarm, one confession."""

from pathlib import Path

alarm_words = ["Cache", "Ate", "Database"]
parenthetical_blame = "the intern named it temporary"


def page_the_team() -> str:
    # The alert sounds like a monster movie; the cause is pure naming debt.
    return f"{' '.join(alarm_words)} ({parenthetical_blame})"


if __name__ == "__main__":
    alert = page_the_team()
    assert len(alert) <= 140 and len(alert.split(" (")[0].split()) == 3 and alert.endswith(")")
    sink = Path("/output/entry.txt")
    sink.parent.mkdir(parents=True, exist_ok=True)
    sink.write_text(alert, encoding="utf-8")
    print(alert)
