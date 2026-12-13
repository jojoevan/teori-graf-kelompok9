"""
Verifikasi: menghitung panjang LIS dengan cara lain (patience sorting / DP
dengan binary search, O(n log n)). Hasilnya dibandingkan dengan hasil tree
untuk membuktikan bahwa algoritma tree benar.

tails[k] = nilai akhir terkecil dari subsequence naik dengan panjang k+1
yang sudah ditemukan sejauh ini. Panjang LIS = len(tails).
"""

from bisect import bisect_left, bisect_right
from typing import Sequence

Number = int | float


def lis_length(sequence: Sequence[Number], strict: bool = True) -> int:
    tails: list[Number] = []
    # strict    : angka yang sama TIDAK boleh menyambung -> bisect_left
    # non-strict: angka yang sama boleh menyambung       -> bisect_right
    find = bisect_left if strict else bisect_right
    for x in sequence:
        pos = find(tails, x)
        if pos == len(tails):
            tails.append(x)
        else:
            tails[pos] = x
    return len(tails)
