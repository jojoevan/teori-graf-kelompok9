# Tugas Praktikum 1: Largest Monotonically Increasing Subsequence

Teori Graph (EF234304), Pertemuan III: Tree. Program ini mencari subsequence naik
terpanjang dari sebuah urutan bilangan dengan **pendekatan tree** (slide hal. 3),
lalu memverifikasi hasilnya dengan algoritma DP.

Contoh dari slide: `4, 1, 13, 7, 0, 2, 8, 11, 3`, dengan panjang LIS = 4:
`4,7,8,11` · `1,7,8,11` · `1,2,8,11` · `0,2,8,11`

## Cara menjalankan

Butuh Python 3.10 atau lebih baru, tanpa library tambahan.

```bash
python3 main.py                          # menu interaktif
python3 main.py 4 1 13 7 0 2 8 11 3      # langsung hitung
python3 main.py --example --tree --steps # contoh slide + gambar tree + langkah
python3 main.py --random 15 --seed 1     # urutan acak
python3 main.py --file contoh_input.txt  # baca dari file
python3 main.py --help                   # semua opsi
```

Menjalankan pengujian:

```bash
python3 -m unittest discover -s tests -v
```

## Fitur

| Fitur | Menu | Opsi CLI |
|---|---|---|
| Input manual (pemisah spasi/koma/titik koma, mendukung negatif & desimal) | 1 | `angka...` |
| Contoh dari slide | 2 | `-e` |
| Urutan acak (jumlah, rentang, seed) | 3 | `-r N --min --max --seed` |
| Baca dari file | 4 | `-f FILE` |
| Semua LIS beserta posisinya + jumlah LIS | 5 | (default) |
| Gambar tree (ASCII) | 6 | `-t` |
| Langkah demi langkah pembentukan tree | 7 | `-s` |
| Mode strict (`<`) / non-strict (`<=`) | 8 | `-n` |
| Batas jumlah LIS yang ditampilkan | 8 | `-l N` (0 = semua) |
| Hanya LIS dengan deretan nilai berbeda | 8 | `-u` |
| Simpan laporan ke file | 9 | `-o FILE` |
| Output JSON | – | `--json` |
| Verifikasi otomatis dengan DP | selalu | selalu |

## Struktur file

| File | Isi |
|---|---|
| `lis_tree.py` | Inti algoritma: pembentukan tree, panjang, jumlah, dan semua LIS |
| `lis_dp.py` | Algoritma pembanding (patience sorting, O(n log n)) untuk verifikasi |
| `sequence_input.py` | Parsing input, baca file, urutan acak, contoh slide |
| `formatting.py` | Laporan, gambar tree, penjelasan langkah, dan JSON |
| `main.py` | Antarmuka: argumen CLI dan menu interaktif |
| `tests/test_lis.py` | Pengujian, termasuk perbandingan dengan brute force |
| `GLOSSARY.md` | Daftar istilah |

## Kompleksitas

- Pembentukan tree: O(n²), karena setiap angka dibandingkan dengan semua vertex sebelumnya.
- Verifikasi DP: O(n log n).
- Jumlah LIS dihitung tanpa mendaftar semuanya, jadi tetap cepat walaupun jumlahnya sangat besar.
