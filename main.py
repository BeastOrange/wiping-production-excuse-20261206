"""Generate the single-line production-wipe excuse entry."""

from pathlib import Path

EXCUSE = (
    "Wait, why did db:reset take eleven seconds, staging only has forty rows... "
    "no no no, who put the prod URI in .env.example?!"
)

OUTPUT_PATHS = (
    Path("/output/entry.txt"),
    Path("/tmp/entry.txt"),
    Path("./output/entry.txt"),
)


def main() -> None:
    """Write the production-wipe excuse to the first writable output path."""
    for path in OUTPUT_PATHS:
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(EXCUSE + "\n", encoding="utf-8")
            return
        except Exception:
            continue


if __name__ == "__main__":
    main()
