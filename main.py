"""Read the morning lie and check the contest limits."""

from pathlib import Path


def read_entry() -> str:
    source = Path(__file__).with_name("ENTRY.txt")
    entry = source.read_text(encoding="ascii").removesuffix("\n")
    if not entry.isprintable() or not 1 <= len(entry) <= 240:
        raise ValueError("Expected 1 to 240 printable ASCII characters")
    if not entry.endswith(".") or any(mark in entry[:-1] for mark in ".!?"):
        raise ValueError("Expected one sentence ending in a period")
    return entry


def main(output_dir: Path = Path("/output")) -> None:
    entry = read_entry()
    if output_dir.is_dir():
        (output_dir / "entry.txt").write_bytes(entry.encode("utf-8"))
    print(entry)


if __name__ == "__main__":
    main()
