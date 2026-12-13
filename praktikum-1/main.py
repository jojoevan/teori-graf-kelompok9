"""
Program Tugas Praktikum 1 - Teori Graph (Tree)
Largest Monotonically Increasing Subsequence dengan pendekatan tree.

Cara pakai:
  python3 main.py                         -> menu interaktif
  python3 main.py 4 1 13 7 0 2 8 11 3     -> langsung hitung
  python3 main.py --example --tree --steps
  python3 main.py --help                  -> semua opsi
"""

from __future__ import annotations

import argparse
import json
import sys

from formatting import fmt_sequence, mode_name, render_report, render_steps, render_tree, report_dict
from lis_tree import LISTree
from sequence_input import SLIDE_EXAMPLE, parse_sequence, random_sequence, read_sequence_file

DEFAULT_LIMIT = 20


# ======================================================================
# Mode argumen (non-interaktif)
# ======================================================================
def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="Mencari Largest Monotonically Increasing Subsequence dengan pendekatan tree.",
        epilog="Tanpa argumen sumber data, program masuk ke menu interaktif.",
    )
    src = p.add_argument_group("sumber urutan (pilih salah satu)")
    src.add_argument("numbers", nargs="*", help="urutan bilangan, contoh: 4 1 13 7 atau \"4,1,13,7\"")
    src.add_argument("-e", "--example", action="store_true", help="pakai contoh dari slide (hal. 3)")
    src.add_argument("-f", "--file", help="baca urutan dari file teks")
    src.add_argument("-r", "--random", type=int, metavar="N", help="bangkitkan N angka acak")

    rnd = p.add_argument_group("pengaturan angka acak")
    rnd.add_argument("--min", type=int, default=0, help="batas bawah angka acak (default 0)")
    rnd.add_argument("--max", type=int, default=20, help="batas atas angka acak (default 20)")
    rnd.add_argument("--seed", type=int, help="seed agar hasil acak bisa diulang")

    opt = p.add_argument_group("opsi hasil")
    opt.add_argument("-n", "--non-strict", action="store_true", help="angka sama boleh berurutan (a <= b)")
    opt.add_argument("-t", "--tree", action="store_true", help="tampilkan gambar tree")
    opt.add_argument("-s", "--steps", action="store_true", help="tampilkan langkah pembentukan tree")
    opt.add_argument("-l", "--limit", type=int, default=DEFAULT_LIMIT,
                     help=f"maksimal LIS yang ditampilkan, 0 = semua (default {DEFAULT_LIMIT})")
    opt.add_argument("-u", "--unique", action="store_true", help="hanya LIS dengan deretan nilai berbeda")
    opt.add_argument("-o", "--output", help="simpan laporan ke file")
    opt.add_argument("--json", action="store_true", help="keluarkan hasil dalam format JSON")
    return p


def sequence_from_args(args: argparse.Namespace) -> list | None:
    """Mengambil urutan dari argumen. None jika tidak ada sumber yang diberikan."""
    sources = sum([bool(args.numbers), args.example, args.file is not None, args.random is not None])
    if sources > 1:
        raise ValueError("pilih hanya satu sumber urutan (angka, --example, --file, atau --random)")
    if args.numbers:
        return parse_sequence(" ".join(args.numbers))
    if args.example:
        return list(SLIDE_EXAMPLE)
    if args.file is not None:
        return read_sequence_file(args.file)
    if args.random is not None:
        return random_sequence(args.random, args.min, args.max, args.seed)
    return None


def run_cli(args: argparse.Namespace, sequence: list) -> None:
    limit = None if args.limit == 0 else args.limit
    tree = LISTree(sequence, strict=not args.non_strict)
    if args.json:
        text = json.dumps(report_dict(tree, limit, args.unique), indent=2)
    else:
        text = render_report(tree, limit, args.unique, show_tree=args.tree, show_steps=args.steps)
    print(text)
    if args.output:
        save(args.output, text)


def save(path: str, text: str) -> None:
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"\nLaporan disimpan ke: {path}")


# ======================================================================
# Mode menu interaktif
# ======================================================================
class InteractiveApp:
    def __init__(self) -> None:
        self.sequence: list = list(SLIDE_EXAMPLE)
        self.strict = True
        self.limit: int | None = DEFAULT_LIMIT
        self.unique = False

    def tree(self) -> LISTree:
        return LISTree(self.sequence, strict=self.strict)

    def run(self) -> None:
        actions = {
            "1": self.input_manual,
            "2": self.use_example,
            "3": self.input_random,
            "4": self.input_file,
            "5": self.show_result,
            "6": self.show_tree,
            "7": self.show_steps,
            "8": self.settings,
            "9": self.save_report,
        }
        while True:
            self.print_menu()
            choice = ask("Pilih menu: ")
            if choice == "0":
                print("Terima kasih!")
                return
            action = actions.get(choice)
            if action is None:
                print("Pilihan tidak dikenal, coba lagi.")
                continue
            try:
                action()
            except (ValueError, OSError) as e:
                print(f"Error: {e}")
            pause()

    def print_menu(self) -> None:
        limit = "semua" if self.limit is None else self.limit
        print()
        print("=" * 60)
        print("  LARGEST MONOTONICALLY INCREASING SUBSEQUENCE (TREE)")
        print("=" * 60)
        print(f"  Urutan aktif : {shorten(fmt_sequence(self.sequence))}")
        print(f"  Mode         : {mode_name(self.strict)}")
        print(f"  Batas tampil : {limit} LIS | Nilai unik: {'ya' if self.unique else 'tidak'}")
        print("-" * 60)
        print("  1. Masukkan urutan secara manual")
        print("  2. Gunakan contoh dari slide (hal. 3)")
        print("  3. Bangkitkan urutan acak")
        print("  4. Baca urutan dari file")
        print("  5. Tampilkan hasil LIS")
        print("  6. Tampilkan gambar tree")
        print("  7. Tampilkan langkah pembentukan tree")
        print("  8. Pengaturan (mode, batas tampil, nilai unik)")
        print("  9. Simpan laporan lengkap ke file")
        print("  0. Keluar")
        print("-" * 60)

    # --- sumber urutan -------------------------------------------------
    def set_sequence(self, sequence: list) -> None:
        if not sequence:
            raise ValueError("urutan tidak boleh kosong")
        self.sequence = sequence
        print(f"Urutan aktif sekarang: {shorten(fmt_sequence(sequence))}")

    def input_manual(self) -> None:
        text = ask("Masukkan angka (pisahkan dengan spasi/koma): ")
        self.set_sequence(parse_sequence(text))

    def use_example(self) -> None:
        self.set_sequence(list(SLIDE_EXAMPLE))

    def input_random(self) -> None:
        n = ask_int("Jumlah angka", 10)
        low = ask_int("Batas bawah", 0)
        high = ask_int("Batas atas", 20)
        self.set_sequence(random_sequence(n, low, high))

    def input_file(self) -> None:
        path = ask("Path file: ")
        self.set_sequence(read_sequence_file(path))

    # --- hasil ---------------------------------------------------------
    def show_result(self) -> None:
        print(render_report(self.tree(), self.limit, self.unique))

    def show_tree(self) -> None:
        print(render_tree(self.tree()))

    def show_steps(self) -> None:
        print(render_steps(self.tree()))

    def save_report(self) -> None:
        path = ask("Simpan ke file (default: hasil_lis.txt): ") or "hasil_lis.txt"
        text = render_report(self.tree(), self.limit, self.unique, show_tree=True, show_steps=True)
        save(path, text)

    def settings(self) -> None:
        print("  a. Ganti mode strict / non-strict")
        print("  b. Atur batas jumlah LIS yang ditampilkan")
        print("  c. Aktif/nonaktifkan tampilan nilai unik")
        choice = ask("Pilih: ").lower()
        if choice == "a":
            self.strict = not self.strict
            print(f"Mode sekarang: {mode_name(self.strict)}")
        elif choice == "b":
            n = ask_int("Batas (0 = semua)", DEFAULT_LIMIT)
            if n < 0:
                raise ValueError("batas tidak boleh negatif")
            self.limit = None if n == 0 else n
        elif choice == "c":
            self.unique = not self.unique
            print(f"Nilai unik: {'ya' if self.unique else 'tidak'}")
        else:
            print("Pilihan tidak dikenal.")


def ask(prompt: str) -> str:
    return input(prompt).strip()


def ask_int(label: str, default: int) -> int:
    text = ask(f"{label} [{default}]: ")
    if not text:
        return default
    try:
        return int(text)
    except ValueError:
        raise ValueError(f"'{text}' bukan bilangan bulat") from None


def pause() -> None:
    ask("\nTekan Enter untuk kembali ke menu...")


def shorten(text: str, width: int = 44) -> str:
    return text if len(text) <= width else text[: width - 3] + "..."


# ======================================================================
def main() -> int:
    args = build_parser().parse_args()
    try:
        sequence = sequence_from_args(args)
        if sequence is None:
            InteractiveApp().run()
        else:
            run_cli(args, sequence)
    except (ValueError, OSError) as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    except (KeyboardInterrupt, EOFError):
        print("\nProgram dihentikan.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
