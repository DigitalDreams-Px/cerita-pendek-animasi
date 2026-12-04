#!/usr/bin/env python3
"""Cerita Pendek Terbaik untuk Animasi AI.

Writes one original short story in Indonesian (at most 1000 characters)
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt) and prints it.
Standard library only; no network access.
"""

import os

STORY = (
    "Setiap sore, Laras melipat perahu kertas dari surat-surat ayahnya "
    "yang tak pernah terkirim. Di tiap perahu ia menulis satu kalimat — "
    "\u201cAyah, hari ini aku juara lomba lari\u201d — lalu melepaskannya "
    "ke sungai di belakang rumah.\n\n"
    "Suatu malam hujan, sebuah perahu kembali. Basah, miring, tapi masih "
    "mengapung. Di dalamnya bukan surat, melainkan seekor kunang-kunang "
    "yang berkedip pelan, seperti lampu kecil yang menunggu.\n\n"
    "Laras tertawa sambil menangis. Ia menaruh kunang-kunang itu di toples "
    "kaca, menggantungnya di jendela, dan sejak malam itu, setiap kali ia "
    "rindu, cahaya itu berkedip dua kali — seolah ayahnya menjawab dari "
    "jauh: \u201cAku mendengarmu.\u201d"
)


def main() -> None:
    # Gate check: the story must be 1-1000 characters, not only whitespace.
    assert 1 <= len(STORY) <= 1000 and STORY.strip(), "story fails the gate"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(STORY)
    print(STORY)
    print(f"\n[chars: {len(STORY)}]")


if __name__ == "__main__":
    main()
