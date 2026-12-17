"""Save the Burnt Rice: A Three-Step Kitchen Rescue — make.fun entry."""

from pathlib import Path

ENTRY = (
    "1) Off the heat, never stir: spoon the pale top layer into a bowl, "
    "stopping well above the dark crust. 2) Fluff gently, spread thin, and "
    "let smoky steam escape for 2 minutes. 3) Cover with a damp "
    "towel under the lid for 5 minutes to catch the last odor, then serve."
)


def main() -> None:
    text = ENTRY + "\n"
    try:
        target = Path("/output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
    except OSError:
        target = Path(__file__).resolve().parent / "output" / "entry.txt"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
