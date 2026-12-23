import os
from pathlib import Path

# One unsent text, said plainly instead of the usual deflection.
MESSAGE = (
    "hey, I'm not fine and I'm not just busy, I ate lunch in my car in "
    "the parking garage today so I wouldn't cry at my desk."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(MESSAGE, encoding="utf-8")


if __name__ == "__main__":
    main()
