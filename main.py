from pathlib import Path

EXCUSE = (
    "Wait, why did db:reset take eleven seconds, staging only has forty rows... "
    "no no no, who put the prod URI in .env.example?!"
)


def main() -> None:
    """Write the production-wipe excuse to the first writable output path."""
    for target in ("/output/entry.txt", "/tmp/entry.txt", "./output/entry.txt"):
        path = Path(target)
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(EXCUSE + "\n", encoding="utf-8")
            return
        except Exception:
            continue


if __name__ == "__main__":
    main()
