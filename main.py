"""Write a New Year's letter from a student to a teacher."""

import os
from pathlib import Path

LETTER = """Dear Ms. Alvarez,

I don't really know how to start this, so I'll just say it: Happy New Year, and thank you.

I still think about October, when I froze reading out loud. Everyone was looking at me and my voice just stopped. You said, "Take your time," and looked back down at your book, like it was nothing. Everyone else did too. I finished the paragraph. It wasn't great, but I finished it.

Thank you also for writing "closer than you think" on my essay, not just marking what was wrong. I kept that page. I still start some homework too late (sorry), but I don't quit on the first draft anymore.

I hope the new year is kind to you in small ways: a class that laughs at your jokes the first time, a real lunch break, one Sunday with no papers following you home. And I hope I get braver about raising my hand without practicing the sentence three times first.

Happy New Year, Ms. Alvarez. I'm glad I was in your class.

- Maya, 3rd period (the quiet one by the window)
"""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LETTER, encoding="utf-8")


if __name__ == "__main__":
    main()
