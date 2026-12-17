"""Write one short, funny text message in a grandma's voice."""

from pathlib import Path

LINE = (
    "HI SWEETIE, CAPS LOCK IS STUCK AND SO IS GRANDPA IN THE PANTRY. "
    "BRING BUTTER, HE NEEDS SLIDING OUT. LOVE, GRANDMA"
)


def main() -> None:
    if "\n" in LINE or "  " in LINE:
        raise ValueError("the entry must be a single, cleanly spaced line")
    if not LINE.endswith("LOVE, GRANDMA"):
        raise ValueError("the entry must keep grandma's sign-off")
    if not 1 <= len(LINE) <= 120:
        raise ValueError(f"line is {len(LINE)} characters; the limit is 120")
    if not LINE.strip():
        raise ValueError("line must not be blank")

    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")
    print(f"Wrote {len(LINE)} characters to {output}")


if __name__ == "__main__":
    main()
