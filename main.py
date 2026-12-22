"""One-line excuse for forgetting to reply to a text."""

import os

LINE = (
    "Sorry — I saw your text, said \"I'll reply after this episode,\" and that show "
    "has since been renewed for four more seasons, all better written than my reply.",
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
