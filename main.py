#!/usr/bin/env python3
"""Entry for make.fun bounty: Cerita Pendek Terbaik untuk Animasi AI.

Writes one original Indonesian short story to /output/entry.txt.
Python standard library only. Deterministic: same output every run.
Gate: UTF-8 text, 1-1000 characters, not only whitespace.
"""

import os

STORY = (
    "Di ujung pasar malam, di antara kios lampu minyak, "
    "ada lapak kecil tanpa nama. Di atas meja kayu berjejer botol-botol kaca: "
    "tawa anak kecil, deru hujan di atap seng, lagu nina bobo yang setengah terlupa.\n\n"
    "Penjaganya, Nenek Sari, tak pernah memanggil pembeli. "
    "Ia hanya menunggu orang yang matanya mencari sesuatu yang hilang.\n\n"
    "Malam itu, seorang anak bernama Dimas berhenti. "
    "Tangannya menggenggam koin yang sudah menghitam. "
    "\"Ada suara nenekku?\" bisiknya. \"Ia biasa menyanyikan lagu tentang bulan.\"\n\n"
    "Nenek Sari mengambil botol paling kecil dari rak tertinggi. "
    "\"Ada,\" katanya. \"Tapi harganya bukan koin. Harganya satu kenangan.\"\n\n"
    "Dimas mengangguk tanpa ragu. Ia membuka tutup botol — "
    "cahaya keemasan kecil merembes keluar, dan suara perempuan tua mengalun pelan, "
    "lagu yang ia kira hilang selamanya.\n\n"
    "Ia tersenyum sambil menangis. Di dalam kepalanya, wajah neneknya perlahan memudar — "
    "tetapi lagunya tinggal selamanya. Dan malam itu, "
    "Dimas pulang sambil bersenandung."
)


def main() -> None:
    text = STORY
    assert 1 <= len(text) <= 1000, f"gate failed: {len(text)} chars"
    assert text.strip(), "gate failed: only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
