"""Mengubah hasil LISTree menjadi teks yang enak dibaca (laporan, gambar tree, langkah)."""

from __future__ import annotations

from lis_dp import lis_length
from lis_tree import LISTree, Node, Number

LINE = "=" * 60


def fmt_number(x: Number) -> str:
    return str(x)


def fmt_sequence(values: list[Number]) -> str:
    return ", ".join(fmt_number(v) for v in values)


def mode_name(strict: bool) -> str:
    return "strictly increasing (a < b)" if strict else "non-decreasing (a <= b)"


def fmt_lis(path: list[Node]) -> str:
    """Contoh: '1, 7, 8, 11   (posisi 2, 4, 7, 8)'. Posisi ditampilkan mulai dari 1."""
    values = fmt_sequence([n.value for n in path])
    positions = ", ".join(str(n.index + 1) for n in path)
    return f"{values}   (posisi {positions})"


def render_tree(tree: LISTree) -> str:
    """
    Menggambar tree dalam bentuk teks. Vertex bertanda * adalah bagian dari
    minimal satu LIS. Ditelusuri dengan stack agar aman untuk tree yang dalam.
    """
    marked = tree.nodes_in_some_lis()
    lines = ["ROOT  [level 0]"]
    stack: list[tuple[Node, str, bool]] = [
        (child, "", i == len(tree.root.children) - 1)
        for i, child in reversed(list(enumerate(tree.root.children)))
    ]
    while stack:
        node, prefix, is_last = stack.pop()
        branch = "└── " if is_last else "├── "
        star = " *" if node.index in marked else ""
        lines.append(
            f"{prefix}{branch}{fmt_number(node.value)}  "
            f"[posisi {node.index + 1}, level {node.level}]{star}"
        )
        child_prefix = prefix + ("    " if is_last else "│   ")
        for i, child in reversed(list(enumerate(node.children))):
            stack.append((child, child_prefix, i == len(node.children) - 1))
    lines.append("")
    lines.append("Keterangan: * = vertex yang termasuk dalam minimal satu LIS")
    return "\n".join(lines)


def render_steps(tree: LISTree) -> str:
    """Menjelaskan proses pembentukan tree langkah demi langkah."""
    op = "<" if tree.strict else "<="
    lines = []
    for number, step in enumerate(tree.steps, start=1):
        node = step.node
        x = fmt_number(node.value)
        lines.append(f"Langkah {number}: baca {x} (posisi {node.index + 1})")
        if not step.candidates:
            lines.append(f"  Tidak ada vertex sebelumnya yang {op} {x}.")
            lines.append(f"  -> {x} digantung ke ROOT, level 1")
        else:
            cands = ", ".join(f"{fmt_number(c.value)}[L{c.level}]" for c in step.candidates)
            best = ", ".join(fmt_number(b.value) for b in node.best_parents)
            lines.append(f"  Kandidat parent ({op} {x}): {cands}")
            lines.append(f"  Level tertinggi kandidat = {node.level - 1}, yaitu: {best}")
            lines.append(
                f"  -> {x} digantung ke {fmt_number(node.parent.value)}, level {node.level}"
            )
        lines.append("")
    return "\n".join(lines).rstrip()


def render_report(
    tree: LISTree,
    limit: int | None = 20,
    unique: bool = False,
    show_tree: bool = False,
    show_steps: bool = False,
) -> str:
    """Laporan lengkap: input, mode, panjang, jumlah, daftar LIS, dan verifikasi."""
    lines = [LINE, "  LARGEST MONOTONICALLY INCREASING SUBSEQUENCE (TREE)", LINE]
    lines.append(f"Urutan     : {fmt_sequence(tree.sequence)}")
    lines.append(f"Banyak data: {len(tree.sequence)}")
    lines.append(f"Mode       : {mode_name(tree.strict)}")
    lines.append("")

    if not tree.sequence:
        lines.append("Urutan kosong, tidak ada subsequence yang bisa dicari.")
        return "\n".join(lines)

    if show_steps:
        lines += ["-" * 60, "PROSES PEMBENTUKAN TREE", "-" * 60, render_steps(tree), ""]
    if show_tree:
        lines += ["-" * 60, "TREE YANG TERBENTUK", "-" * 60, render_tree(tree), ""]

    lines += ["-" * 60, "HASIL", "-" * 60]
    lines.append(f"Panjang LIS          : {tree.length}")
    lines.append(f"Jumlah LIS (posisi)  : {tree.count()}")

    results = list(tree.all_lis(limit=limit, unique=unique))
    label = "Daftar LIS (nilai unik)" if unique else "Daftar LIS"
    lines.append(f"{label}:")
    for i, path in enumerate(results, start=1):
        lines.append(f"  {i:>3}. {fmt_lis(path)}")
    if limit is not None and len(results) == limit:
        lines.append(f"  ... (ditampilkan maksimal {limit} LIS; atur batas untuk melihat lebih)")

    lines.append(f"LIS via path tree    : {fmt_lis(tree.tree_path())}")

    # Verifikasi dengan algoritma lain.
    dp = lis_length(tree.sequence, tree.strict)
    status = "COCOK" if dp == tree.length else "TIDAK COCOK!"
    lines.append(f"Verifikasi (DP)      : panjang = {dp} -> {status}")
    return "\n".join(lines)


def report_dict(tree: LISTree, limit: int | None = 20, unique: bool = False) -> dict:
    """Hasil dalam bentuk dict (untuk output JSON)."""
    results = list(tree.all_lis(limit=limit, unique=unique))
    return {
        "sequence": tree.sequence,
        "strict": tree.strict,
        "length": tree.length,
        "count": tree.count(),
        "subsequences": [
            {"values": [n.value for n in p], "positions": [n.index + 1 for n in p]}
            for p in results
        ],
        "verified_by_dp": lis_length(tree.sequence, tree.strict) == tree.length,
    }
