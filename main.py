"""One-line excuse for missing the 9 AM call (make.fun round10)."""

import os

LINE = "My alarm clock unionized overnight, so at 8:59 it downed tools, formed a picket line across my nightstand, and refused to ring until I negotiated better working hours with my pillow."


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
