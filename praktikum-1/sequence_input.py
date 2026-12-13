"""Membaca urutan bilangan dari teks, file, atau membangkitkannya secara acak."""

from __future__ import annotations

import math
import random
import re

Number = int | float

# Contoh urutan dari slide Pertemuan III, hal. 3.
SLIDE_EXAMPLE: list[Number] = [4, 1, 13, 7, 0, 2, 8, 11, 3]


def parse_sequence(text: str) -> list[Number]:
    """
    Mengubah teks seperti "4, 1, 13 7;0" menjadi [4, 1, 13, 7, 0].
    Pemisah yang diterima: spasi, koma, titik koma, dan baris baru.
    Bilangan bulat tetap int, bilangan desimal (pakai titik) menjadi float.
    """
    tokens = [t for t in re.split(r"[\s,;]+", text.strip()) if t]
    numbers: list[Number] = []
    for token in tokens:
        numbers.append(_parse_number(token))
    return numbers


def _parse_number(token: str) -> Number:
    try:
        return int(token)
    except ValueError:
        pass
    try:
        value = float(token)
    except ValueError:
        raise ValueError(f"'{token}' bukan bilangan yang valid") from None
    if not math.isfinite(value):
        raise ValueError(f"'{token}' tidak diizinkan (harus bilangan berhingga)")
    return value


def read_sequence_file(path: str) -> list[Number]:
    with open(path, encoding="utf-8") as f:
        return parse_sequence(f.read())


def random_sequence(n: int, low: int, high: int, seed: int | None = None) -> list[int]:
    if n < 1:
        raise ValueError("jumlah angka minimal 1")
    if low > high:
        raise ValueError("batas bawah tidak boleh lebih besar dari batas atas")
    rng = random.Random(seed)
    return [rng.randint(low, high) for _ in range(n)]
