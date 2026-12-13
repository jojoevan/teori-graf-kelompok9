"""
Inti program: mencari Largest (Longest) Monotonically Increasing Subsequence
dengan pendekatan TREE, sesuai materi Teori Graph Pertemuan III (hal. 3).

Ide utama
---------
1. Buat sebuah ROOT virtual (level 0).
2. Baca angka pada urutan satu per satu dari kiri ke kanan.
3. Untuk setiap angka x, cari semua vertex yang SUDAH ada di tree dan boleh
   berada tepat sebelum x di dalam subsequence naik (nilainya < x untuk mode
   strict, atau <= x untuk mode non-strict). Mereka disebut "kandidat parent".
4. Dari kandidat itu, ambil yang level-nya paling tinggi. Vertex x digantung
   sebagai child dari salah satunya, sehingga level(x) = level tertinggi + 1.
   Jika tidak ada kandidat, x digantung langsung ke ROOT (level 1).
5. Setelah semua angka masuk, level sebuah vertex = panjang subsequence naik
   terpanjang yang BERAKHIR di vertex tersebut. Jadi:
     - panjang LIS  = level maksimum di tree
     - sebuah LIS   = path dari ROOT ke vertex di level maksimum (tanpa ROOT)

Karena tree hanya mengizinkan SATU parent per vertex, semua kandidat yang
sama-sama berada di level tertinggi kita simpan di `best_parents`. Dengan
menelusuri `best_parents` mundur dari vertex di level maksimum, kita bisa
mendapatkan SEMUA LIS, bukan hanya satu.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Iterator, Sequence

Number = int | float


@dataclass(eq=False)
class Node:
    """Satu vertex pada tree. ROOT ditandai dengan index = None."""

    index: int | None  # posisi angka pada urutan (mulai dari 0)
    value: Number | None
    level: int = 0
    parent: Node | None = None
    children: list[Node] = field(default_factory=list)
    # Semua vertex di level tertinggi yang sah menjadi pendahulu vertex ini.
    # Untuk vertex level 1 isinya [ROOT].
    best_parents: list[Node] = field(default_factory=list)

    @property
    def is_root(self) -> bool:
        return self.index is None


@dataclass
class Step:
    """Catatan satu langkah penyisipan, dipakai untuk fitur 'langkah demi langkah'."""

    node: Node
    candidates: list[Node]  # semua kandidat parent (sebelum dipilih yang terbaik)


class LISTree:
    """Tree untuk mencari LIS dari sebuah urutan bilangan."""

    def __init__(self, sequence: Sequence[Number], strict: bool = True):
        self.sequence: list[Number] = list(sequence)
        self.strict = strict
        self.root = Node(index=None, value=None, level=0)
        self.nodes: list[Node] = []  # urut sesuai posisi pada urutan
        self.steps: list[Step] = []

        for i, x in enumerate(self.sequence):
            self._insert(i, x)

    # ------------------------------------------------------------------
    # Pembentukan tree
    # ------------------------------------------------------------------
    def can_precede(self, a: Number, b: Number) -> bool:
        """Apakah a boleh berada tepat sebelum b di subsequence naik?"""
        return a < b if self.strict else a <= b

    def _insert(self, i: int, x: Number) -> None:
        node = Node(index=i, value=x)

        # Langkah 3: kumpulkan kandidat parent dari vertex yang sudah ada.
        candidates = [n for n in self.nodes if self.can_precede(n.value, x)]

        # Langkah 4: pilih kandidat dengan level tertinggi.
        if candidates:
            best_level = max(n.level for n in candidates)
            best = [n for n in candidates if n.level == best_level]
            # Tree hanya punya satu parent. Kita pilih nilai terkecil
            # (jika seri, yang posisinya paling akhir). Pilihan ini tidak
            # memengaruhi level, hanya bentuk gambar tree-nya.
            parent = min(best, key=lambda n: (n.value, -n.index))
        else:
            best_level = 0
            best = [self.root]
            parent = self.root

        node.level = best_level + 1
        node.best_parents = best
        node.parent = parent
        parent.children.append(node)

        self.nodes.append(node)
        self.steps.append(Step(node=node, candidates=candidates))

    # ------------------------------------------------------------------
    # Hasil
    # ------------------------------------------------------------------
    @property
    def length(self) -> int:
        """Panjang LIS = level maksimum di tree (0 untuk urutan kosong)."""
        return max((n.level for n in self.nodes), default=0)

    def end_nodes(self) -> list[Node]:
        """Vertex di level maksimum, yaitu ujung dari setiap LIS."""
        return [n for n in self.nodes if n.level == self.length]

    def count(self) -> int:
        """
        Jumlah LIS (dibedakan berdasarkan posisi), tanpa harus mendaftar
        semuanya. ways[v] = banyaknya LIS-awal yang berakhir di v.
        """
        ways: dict[int, int] = {}
        for node in self.nodes:  # urut posisi, jadi parent selalu sudah dihitung
            if node.best_parents[0].is_root:
                ways[node.index] = 1
            else:
                ways[node.index] = sum(ways[p.index] for p in node.best_parents)
        return sum(ways[n.index] for n in self.end_nodes())

    def tree_path(self) -> list[Node]:
        """Satu LIS yang mengikuti edge tree: path ROOT -> vertex level maksimum."""
        ends = self.end_nodes()
        if not ends:
            return []
        path = []
        node = ends[0]
        while not node.is_root:
            path.append(node)
            node = node.parent
        return path[::-1]

    def all_lis(self, limit: int | None = None, unique: bool = False) -> Iterator[list[Node]]:
        """
        Menghasilkan semua LIS satu per satu.

        Ditelusuri mundur: mulai dari vertex di level maksimum, lalu ke
        best_parents-nya, dan seterusnya sampai level 1. Memakai stack
        (bukan rekursi) supaya aman untuk urutan yang sangat panjang.

        limit  : batas jumlah LIS yang dihasilkan (None = semua)
        unique : jika True, LIS dengan deretan NILAI yang sama hanya diambil
                 sekali (berguna jika urutan mengandung angka kembar)
        """
        if limit is not None and limit <= 0:
            return
        seen: set[tuple[Number, ...]] = set()
        produced = 0

        # Didorong terbalik supaya yang keluar duluan adalah posisi terkecil.
        stack: list[tuple[Node, tuple[Node, ...]]] = [
            (end, ()) for end in reversed(self.end_nodes())
        ]
        while stack:
            node, suffix = stack.pop()
            path = (node,) + suffix
            if node.level == 1:
                if unique:
                    key = tuple(n.value for n in path)
                    if key in seen:
                        continue
                    seen.add(key)
                yield list(path)
                produced += 1
                if limit is not None and produced >= limit:
                    return
            else:
                for parent in reversed(node.best_parents):
                    stack.append((parent, path))

    def nodes_in_some_lis(self) -> set[int]:
        """Posisi semua vertex yang menjadi bagian dari minimal satu LIS."""
        marked: set[int] = set()
        stack = list(self.end_nodes())
        while stack:
            node = stack.pop()
            if node.is_root or node.index in marked:
                continue
            marked.add(node.index)
            stack.extend(node.best_parents)
        return marked
