# Largest Monotonically Increasing Subsequence

Istilah untuk Tugas Praktikum 1 Teori Graph: mencari subsequence naik terpanjang dari sebuah urutan bilangan dengan pendekatan tree.

## Language

### Urutan & subsequence

**Urutan**:
Deretan bilangan input, yang posisinya dihitung mulai dari 1.
_Avoid_: array, list, deret

**Subsequence**:
Bilangan-bilangan yang diambil dari urutan dengan tetap menjaga urutan posisinya, tidak harus bersebelahan.
_Avoid_: substring, subarray (yang berarti harus bersebelahan)

**Increasing Subsequence**:
Subsequence yang setiap elemennya lebih besar dari elemen sebelumnya (mode strict), atau lebih besar atau sama (mode non-strict).
_Avoid_: deret naik

**Mode Strict**:
Aturan bahwa elemen berikutnya harus lebih besar (`<`). Ini mode default.

**Mode Non-strict**:
Aturan bahwa elemen berikutnya boleh sama atau lebih besar (`<=`). Disebut juga non-decreasing.

**LIS (Longest Increasing Subsequence)**:
Increasing subsequence dengan jumlah elemen terbanyak. Kata "Largest" pada judul tugas berarti terpanjang, bukan jumlah nilai terbesar.
_Avoid_: largest-sum subsequence, subsequence terbesar

**Panjang LIS**:
Jumlah elemen dalam sebuah LIS. Panjang ini sama untuk semua LIS pada urutan yang sama.

**Jumlah LIS**:
Banyaknya LIS yang berbeda, dibedakan menurut posisi elemennya. Dua LIS dengan nilai sama tetapi posisi berbeda dihitung dua kali.

**LIS Nilai Unik**:
LIS yang dibedakan hanya menurut deretan nilainya, sehingga yang posisinya berbeda tetapi nilainya sama dihitung sekali.

### Tree

**ROOT**:
Vertex virtual di level 0 yang tidak mewakili angka apa pun dan menjadi awal dari setiap path.

**Level**:
Jarak sebuah vertex dari ROOT. Level sebuah vertex sama dengan panjang increasing subsequence terpanjang yang berakhir di vertex tersebut.

**Kandidat Parent**:
Vertex yang sudah ada di tree dan boleh berada tepat sebelum angka baru di dalam increasing subsequence.

**Parent Terbaik**:
Kandidat parent yang levelnya paling tinggi. Bisa ada lebih dari satu, dan setiap parent terbaik membuka satu LIS alternatif.
_Avoid_: best predecessor

**Parent (Tree)**:
Satu parent terbaik yang dipilih untuk menjadi edge di gambar tree.
