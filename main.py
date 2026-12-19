"""Entry for the make.fun bounty: the funniest excuse for missing a meeting.

One English sentence of at most 20 words that an employee could actually
say to their boss after forgetting an important meeting. The excuse is
self-inflicted (three alarms, all silenced by hand) and ends on a fact
that has already happened: a colleague's text, timestamped 9:41,
announcing the vote went ahead without the speaker.
"""

ENTRY = (
    "I set three separate alarms for the 9:00 meeting, silenced each, "
    "woke to Priya's 'we voted without you' timestamped 9:41."
)


def main() -> None:
    """Write the entry line to /output/entry.txt and echo it to stdout."""
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
