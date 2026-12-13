# Dokumentasi Tugas Praktikum The Knight's Tour

Repositori ini memuat dua skrip Python untuk menyelesaikan permasalahan The Knight's Tour pada papan catur berukuran 8x8 menggunakan konsep Hamilton path dan Hamilton cycle. File `Knight_Tour_Origin.py` menampilkan hasil langsung di terminal, sedangkan file `Knight_Tour_Extended.py` menambahkan menu awal, pengaman input, dan jendela pop-up animasi berbasis `tkinter`.

## Landasan Teori dan Algoritma

Materi Pertemuan III EF234304 tentang Graph Traversals memodelkan lintasan pada graf melalui konsep Hamilton path dan Hamilton cycle, dengan closed Hamilton path disebut Hamilton cycle. Papan 8x8 dipandang sebagai graf berisi 64 vertex, sedangkan delapan arah lompatan huruf L kuda pada `move_x` dan `move_y` membentuk edge antar vertex.

Mode open tour mencari Hamilton path yang mengunjungi seluruh 64 vertex tepat satu kali dan boleh berakhir di vertex mana pun. Mode closed tour mencari Hamilton cycle, yaitu closed Hamilton path yang berakhir pada kotak yang dapat menyerang kembali vertex awal.

Untuk menyusun Hamilton path dan Hamilton cycle pada setiap percobaan, fungsi `hitung_langkah` menghitung jumlah vertex tetangga yang masih kosong dari setiap kandidat kotak valid pada langkah 2 sampai 64. Program mengumpulkan kandidat dengan derajat sisa terkecil ke dalam `best_option`, lalu memilih satu indeks secara acak memakai `random.choice`. Jika lintasan buntu sebelum vertex ke-64 atau status `closed` tidak sesuai dengan `target_closed`, pencarian diulang dari vertex awal hingga Hamilton path atau Hamilton cycle terbentuk.

## Perbandingan Kedua File

| Aspek | Knight_Tour_Origin.py | Knight_Tour_Extended.py |
| --- | --- | --- |
| Tampilan awal | Langsung mencetak sapaan dan meminta baris serta kolom | Menampilkan menu 1 untuk mulai (Enter juga memilih 1) dan menu 2 untuk keluar |
| Penanganan input koordinat | Mengubah input memakai `int` tanpa menangkap `ValueError` | Memakai `baca_koordinat` yang menangkap `ValueError` lalu memeriksa rentang 0 sampai 7 |
| Batas pengulangan pencarian | Mengulang `while not jalan(...)` tanpa batas percobaan | Membatasi percobaan lewat `MAKS_PERCOBAAN` sebesar 50000 pada `cari_solusi` |
| Bentuk keluaran | Matriks urutan vertex 1 sampai 64 di terminal untuk Hamilton path dan Hamilton cycle | Matriks urutan vertex di terminal ditambah pop-up animasi `tkinter` |
| Modul yang dipakai | Hanya `random` | Memakai `random` dan `tkinter` dengan fallback jika `tkinter` atau display tidak tersedia |
| Validasi jawaban ulang | Membandingkan `YA` dan `TIDAK` secara persis sesuai huruf kapital | Menerapkan `.strip().upper()` agar input huruf kecil tetap diterima |

## File Sederhana Knight_Tour_Origin.py

Skrip ini mempertahankan struktur ringkas hasil konversi langsung ke Python tanpa konstanta tambahan maupun antarmuka grafis. Ini adalah skrip yang menjadi produk utama yang telah kami kerjakan secara manual, sehingga terlihat sederhana.

- Variabel global `ukuran_papan` bernilai 8, tuple `move_x` berisi `(2, 1, -1, -2, -2, -1, 1, 2)`, tuple `move_y` berisi `(1, 2, 2, 1, -1, -2, -2, -1)`, matriks `papan` berukuran 8x8 berisi angka 0, dan penanda `closed` bernilai `False`.
- Fungsi `valid(x, y)` memeriksa apakah indeks berada dalam rentang 0 sampai 7 dan isi `papan[x][y]` masih 0.
- Fungsi `hitung_langkah(x, y)` menghitung banyaknya vertex tetangga valid yang dapat ditempuh dari kotak `(x, y)`.
- Fungsi `jalan(x, y, target_closed)` mengosongkan `papan`, menempatkan angka 1 pada `(x, y)`, mengisi `nomor_langkah` dari 2 hingga 64 dengan memilih kandidat derajat sisa terkecil secara acak, memeriksa apakah vertex ke-64 dapat menyerang `(awal_x, awal_y)` untuk menentukan nilai `closed`, lalu mengembalikan `closed == target_closed`.
- Fungsi `print_papan()` mencetak judul mode `OPEN TOUR` untuk Hamilton path atau `CLOSED TOUR` untuk Hamilton cycle diikuti delapan baris matriks angka selebar tiga karakter per sel.
- Fungsi `main()` meminta baris dan kolom berbasis 1 sampai 8, menguranginya dengan 1 menjadi indeks 0 sampai 7, mencari serta mencetak Hamilton path dan Hamilton cycle secara berurutan, lalu menanyakan pengulangan dengan jawaban `YA` atau `TIDAK`.

Jalankan file ini dari terminal menggunakan perintah berikut.

```bash
python3 Knight_Tour_Origin.py
```

Ketik `YA` atau `TIDAK` dengan huruf kapital saat program menanyakan percobaan posisi lain.

## File Pop-Up Knight_Tour_Extended.py

Skrip ini menjaga pembentukan Hamilton path dan Hamilton cycle yang sama dengan versi sederhana, tetapi memindahkan nilai tetap ke konstanta bernama, menambah pengaman input, dan memvisualisasikan lintasan kuda di jendela `tkinter`. Versi ini sebagai versi eksperimental, sengaja kami tambahkan untuk menunjukkan proses pendalaman materi ini.

- Fungsi `cari_solusi(x, y, target_closed)` memanggil `jalan` maksimal `MAKS_PERCOBAAN` kali sebesar 50000 dan mengembalikan salinan matriks `[baris[:] for baris in papan]`, atau `None` bila belum ditemukan.
- Fungsi `ekstrak_rute(data_papan)` mengubah matriks 8x8 bernilai 1 sampai 64 menjadi daftar `rute` berisi 64 tuple `(baris, kolom)` secara berurutan agar animasi dapat bergerak dari satu vertex ke vertex berikutnya.
- Fungsi `pusat_sel(indeks)` menghitung koordinat piksel tengah setiap kotak menggunakan `MARGIN` sebesar 40 dan `LEBAR_SEL` sebesar 60 pada kanvas berukuran 560x560 piksel.
- Fungsi `gambar_papan(canvas, rute_aktif, jumlah_tampil)` menggambar petak papan 8x8, membedakan warna petak yang sudah dilewati, menuliskan nomor urutan kunjungan di sudut kiri atas setiap petak yang sudah dikunjungi, menggambar bingkai luar, dan menampilkan label baris serta kolom 1 sampai 8.
- Fungsi `gambar_rute(canvas, state, mode_tutup)` memetakan indeks kolom ke sumbu horizontal dan indeks baris ke sumbu vertikal, menarik edge lurus antar pusat vertex dengan mata panah di ujung langkah aktif, menambahkan edge kembali ke vertex awal saat Hamilton cycle mencapai langkah ke-64, menandai vertex awal dengan titik hitam berjari-jari 4 piksel, dan menandai posisi kuda dengan lingkaran hitam berjari-jari 12 piksel.
- Fungsi `tampilkan_popup(rute_open, rute_closed)` memeriksa ketersediaan `tkinter` serta display, menampilkan status mode, urutan vertex dari 1/64 sampai 64/64, dan koordinat aktif berbasis 1 sampai 8, menjalankan animasi otomatis setiap 80 milidetik sesuai `DELAY_MS`, serta menyediakan tombol `Open Tour`, `Closed Tour`, `Ulang`, `Selesai`, dan `Tutup`.
- Fungsi `tampilkan_header()` menampilkan pilihan menu 1 untuk mulai (menekan Enter juga memilih 1) dan menu 2 untuk keluar, sedangkan `baca_koordinat()` membaca input baris serta kolom 1 sampai 8 sambil menangani kesalahan `ValueError`.
- Fungsi `main()` mengatur alur menu, mencetak matriks Hamilton path dan Hamilton cycle di terminal, memanggil `tampilkan_popup` setelah kedua lintasan ditemukan, lalu meminta konfirmasi `YA` atau `TIDAK` setelah jendela pop-up ditutup.

Jalankan file ini dari terminal menggunakan perintah berikut.

```bash
python3 Knight_Tour_Extended.py
```

Jika modul `tkinter` belum tersedia di Linux atau WSL, pasang paket `python3-tk` terlebih dahulu. Apabila program dijalankan di lingkungan tanpa display, matriks angka tetap dicetak di terminal disertai pesan bahwa pop-up GUI tidak tersedia.
