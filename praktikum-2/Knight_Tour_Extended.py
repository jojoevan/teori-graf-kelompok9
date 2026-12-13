import random

try:
    import tkinter as tk
except ImportError:
    tk = None

ukuran_papan = 8
move_x = (2, 1, -1, -2, -2, -1, 1, 2)
move_y = (1, 2, 2, 1, -1, -2, -2, -1)
papan = [[0 for _ in range(ukuran_papan)] for _ in range(ukuran_papan)]
closed = False

BATAS_BAWAH = 0
NILAI_KOSONG = 0
LANGKAH_AWAL = 1
LANGKAH_KEDUA = 2
SATU = 1
BATAS_MIN_LANGKAH = 9
TOTAL_KOTAK = ukuran_papan * ukuran_papan
LEBAR_SEL = 60
MARGIN = 40
PEMBAGI_TENGAH = 2
PANJANG_PAPAN = ukuran_papan * LEBAR_SEL
UKURAN_KANVAS = PANJANG_PAPAN + MARGIN * PEMBAGI_TENGAH
JARAK_LABEL = 16
RADIUS_TITIK_AWAL = 4
RADIUS_KUDA = 12
TEBAL_GARIS = 2
UKURAN_FONT_LABEL = 10
UKURAN_FONT_ANGKA = 8
GESER_ANGKA = 5
DELAY_MS = 80
MAKS_PERCOBAAN = 50000
BENTUK_PANAH = (10, 12, 5)
LEBAR_GARIS = 52
GARIS_TEBAL = "=" * LEBAR_GARIS
GARIS_TIPIS = "-" * LEBAR_GARIS

MENU_MULAI = "1"
MENU_KELUAR = "2"

WARNA_LATAR = "#f5f5f5"
WARNA_TERANG = "#ffffff"
WARNA_GELAP = "#e2e5e9"
WARNA_JEJAK_TERANG = "#edf1f5"
WARNA_JEJAK_GELAP = "#d5dce3"
WARNA_HITAM = "#000000"
WARNA_TEKS = "#111111"
WARNA_ANGKA = "#4b5563"


def valid(x, y):
    return BATAS_BAWAH <= x < ukuran_papan and BATAS_BAWAH <= y < ukuran_papan and papan[x][y] == NILAI_KOSONG


def hitung_langkah(x, y):
    jumlah_langkah = NILAI_KOSONG
    for i in range(ukuran_papan):
        if valid(x + move_x[i], y + move_y[i]):
            jumlah_langkah += SATU
    return jumlah_langkah


def jalan(x, y, target_closed):
    global closed
    awal_x = x
    awal_y = y

    for i in range(ukuran_papan):
        for j in range(ukuran_papan):
            papan[i][j] = NILAI_KOSONG
    papan[x][y] = LANGKAH_AWAL
    closed = False

    for nomor_langkah in range(LANGKAH_KEDUA, TOTAL_KOTAK + SATU):
        min_langkah = BATAS_MIN_LANGKAH
        best_option = []

        for i in range(ukuran_papan):
            banyak_x = x + move_x[i]
            banyak_y = y + move_y[i]
            if valid(banyak_x, banyak_y):
                jumlah_langkah = hitung_langkah(banyak_x, banyak_y)
                if jumlah_langkah < min_langkah:
                    min_langkah = jumlah_langkah
                    best_option = [i]
                elif jumlah_langkah == min_langkah:
                    best_option.append(i)

        if not best_option:
            return False

        best_index = random.choice(best_option)
        x += move_x[best_index]
        y += move_y[best_index]
        papan[x][y] = nomor_langkah

    for i in range(ukuran_papan):
        if x + move_x[i] == awal_x and y + move_y[i] == awal_y:
            closed = True

    return closed == target_closed


def cari_solusi(x, y, target_closed):
    jumlah_percobaan = NILAI_KOSONG
    while jumlah_percobaan < MAKS_PERCOBAAN:
        jumlah_percobaan += SATU
        if jalan(x, y, target_closed):
            return [baris[:] for baris in papan]
    return None


def ekstrak_rute(data_papan):
    rute = [(NILAI_KOSONG, NILAI_KOSONG)] * TOTAL_KOTAK
    for i in range(ukuran_papan):
        for j in range(ukuran_papan):
            nomor_urut = data_papan[i][j]
            rute[nomor_urut - SATU] = (i, j)
    return rute


def print_papan():
    label_mode = "CLOSED" if closed else "OPEN"
    print(f"### KNIGHT'S TOUR ({label_mode} TOUR) ###")
    for i in range(ukuran_papan):
        print("".join(f"{papan[i][j]:3d}" for j in range(ukuran_papan)))
    print()


def pusat_sel(indeks):
    return MARGIN + indeks * LEBAR_SEL + LEBAR_SEL // PEMBAGI_TENGAH


def gambar_papan(canvas, rute_aktif, jumlah_tampil):
    canvas.delete("all")
    sudah_dilewati = {rute_aktif[idx]: idx + SATU for idx in range(jumlah_tampil)}

    for i in range(ukuran_papan):
        y_atas = MARGIN + i * LEBAR_SEL
        y_bawah = y_atas + LEBAR_SEL
        for j in range(ukuran_papan):
            x_kiri = MARGIN + j * LEBAR_SEL
            x_kanan = x_kiri + LEBAR_SEL
            kotak_gelap = (i + j) % PEMBAGI_TENGAH == SATU
            if (i, j) in sudah_dilewati:
                warna_sel = WARNA_JEJAK_GELAP if kotak_gelap else WARNA_JEJAK_TERANG
            else:
                warna_sel = WARNA_GELAP if kotak_gelap else WARNA_TERANG
            canvas.create_rectangle(x_kiri, y_atas, x_kanan, y_bawah, fill=warna_sel, outline=WARNA_GELAP)
            if (i, j) in sudah_dilewati:
                canvas.create_text(
                    x_kiri + GESER_ANGKA,
                    y_atas + GESER_ANGKA,
                    text=str(sudah_dilewati[(i, j)]),
                    anchor="nw",
                    fill=WARNA_ANGKA,
                    font=("Consolas", UKURAN_FONT_ANGKA),
                )

    batas_akhir = MARGIN + PANJANG_PAPAN
    canvas.create_rectangle(MARGIN, MARGIN, batas_akhir, batas_akhir, outline=WARNA_HITAM, width=TEBAL_GARIS)

    for indeks in range(ukuran_papan):
        titik_label = pusat_sel(indeks)
        nomor_label = str(indeks + SATU)
        canvas.create_text(
            titik_label,
            MARGIN - JARAK_LABEL,
            text=nomor_label,
            fill=WARNA_TEKS,
            font=("Consolas", UKURAN_FONT_LABEL, "bold"),
        )
        canvas.create_text(
            MARGIN - JARAK_LABEL,
            titik_label,
            text=nomor_label,
            fill=WARNA_TEKS,
            font=("Consolas", UKURAN_FONT_LABEL, "bold"),
        )


def gambar_rute(canvas, state, mode_tutup):
    rute_aktif = state["closed"] if mode_tutup else state["open"]
    jumlah_tampil = state["indeks"]

    for idx in range(jumlah_tampil - SATU):
        asal_x, asal_y = rute_aktif[idx]
        tujuan_x, tujuan_y = rute_aktif[idx + SATU]
        panah_akhir = idx + LANGKAH_KEDUA == jumlah_tampil and not (mode_tutup and jumlah_tampil == TOTAL_KOTAK)
        opsi_panah = tk.LAST if panah_akhir else tk.NONE
        canvas.create_line(
            pusat_sel(asal_y),
            pusat_sel(asal_x),
            pusat_sel(tujuan_y),
            pusat_sel(tujuan_x),
            fill=WARNA_HITAM,
            width=TEBAL_GARIS,
            arrow=opsi_panah,
            arrowshape=BENTUK_PANAH,
        )

    awal_x, awal_y = rute_aktif[BATAS_BAWAH]
    if mode_tutup and jumlah_tampil == TOTAL_KOTAK:
        akhir_x, akhir_y = rute_aktif[TOTAL_KOTAK - SATU]
        canvas.create_line(
            pusat_sel(akhir_y),
            pusat_sel(akhir_x),
            pusat_sel(awal_y),
            pusat_sel(awal_x),
            fill=WARNA_HITAM,
            width=TEBAL_GARIS,
            arrow=tk.LAST,
            arrowshape=BENTUK_PANAH,
        )

    canvas.create_oval(
        pusat_sel(awal_y) - RADIUS_TITIK_AWAL,
        pusat_sel(awal_x) - RADIUS_TITIK_AWAL,
        pusat_sel(awal_y) + RADIUS_TITIK_AWAL,
        pusat_sel(awal_x) + RADIUS_TITIK_AWAL,
        fill=WARNA_HITAM,
        outline=WARNA_HITAM,
    )

    kuda_x, kuda_y = rute_aktif[jumlah_tampil - SATU]
    pusat_x = pusat_sel(kuda_y)
    pusat_y = pusat_sel(kuda_x)
    canvas.create_oval(
        pusat_x - RADIUS_KUDA,
        pusat_y - RADIUS_KUDA,
        pusat_x + RADIUS_KUDA,
        pusat_y + RADIUS_KUDA,
        fill=WARNA_HITAM,
        outline=WARNA_HITAM,
    )


def tampilkan_popup(rute_open, rute_closed):
    if tk is None:
        print("Modul tkinter tidak tersedia; pasang python3-tk untuk pop-up.")
        return
    try:
        root = tk.Tk()
    except tk.TclError:
        print("Pop-up GUI tidak tersedia di lingkungan tanpa display.")
        return

    awal_x, awal_y = rute_open[BATAS_BAWAH]
    root.title(f"Knight's Tour 8x8 - Start ({awal_x + SATU}, {awal_y + SATU})")
    root.configure(bg=WARNA_LATAR)
    root.resizable(False, False)

    state = {
        "open": rute_open,
        "closed": rute_closed,
        "mode_tutup": False,
        "indeks": LANGKAH_AWAL,
        "job": None,
    }

    info_var = tk.StringVar()
    tk.Label(
        root,
        textvariable=info_var,
        bg=WARNA_LATAR,
        fg=WARNA_TEKS,
        font=("Consolas", UKURAN_FONT_LABEL, "bold"),
    ).pack(pady=(MARGIN // PEMBAGI_TENGAH, BATAS_BAWAH))

    canvas = tk.Canvas(
        root,
        width=UKURAN_KANVAS,
        height=UKURAN_KANVAS,
        bg=WARNA_LATAR,
        highlightthickness=BATAS_BAWAH,
    )
    canvas.pack()

    def render():
        mode_tutup = state["mode_tutup"]
        rute_aktif = state["closed"] if mode_tutup else state["open"]
        gambar_papan(canvas, rute_aktif, state["indeks"])
        gambar_rute(canvas, state, mode_tutup)
        posisi_x, posisi_y = rute_aktif[state["indeks"] - SATU]
        nama_mode = "CLOSED TOUR" if mode_tutup else "OPEN TOUR"
        info_var.set(
            f"{nama_mode} | Langkah {state['indeks']}/{TOTAL_KOTAK} | Posisi ({posisi_x + SATU}, {posisi_y + SATU})"
        )

    def batal_timer():
        if state["job"] is not None:
            root.after_cancel(state["job"])
            state["job"] = None

    def langkah_berikut():
        state["job"] = None
        if state["indeks"] < TOTAL_KOTAK:
            state["indeks"] += SATU
            render()
            state["job"] = root.after(DELAY_MS, langkah_berikut)

    def ganti_mode(mode_baru):
        batal_timer()
        state["mode_tutup"] = mode_baru
        state["indeks"] = LANGKAH_AWAL
        render()
        state["job"] = root.after(DELAY_MS, langkah_berikut)

    def selesaikan():
        batal_timer()
        state["indeks"] = TOTAL_KOTAK
        render()

    baris_tombol = tk.Frame(root, bg=WARNA_LATAR)
    baris_tombol.pack(pady=(BATAS_BAWAH, MARGIN // PEMBAGI_TENGAH))
    tk.Button(baris_tombol, text="Open Tour", command=lambda: ganti_mode(False)).pack(side=tk.LEFT, padx=GESER_ANGKA)
    tk.Button(baris_tombol, text="Closed Tour", command=lambda: ganti_mode(True)).pack(side=tk.LEFT, padx=GESER_ANGKA)
    tk.Button(baris_tombol, text="Ulang", command=lambda: ganti_mode(state["mode_tutup"])).pack(side=tk.LEFT, padx=GESER_ANGKA)
    tk.Button(baris_tombol, text="Selesai", command=selesaikan).pack(side=tk.LEFT, padx=GESER_ANGKA)
    tk.Button(baris_tombol, text="Tutup", command=root.destroy).pack(side=tk.LEFT, padx=GESER_ANGKA)

    root.lift()
    root.attributes("-topmost", True)
    root.after_idle(root.attributes, "-topmost", False)
    render()
    state["job"] = root.after(DELAY_MS, langkah_berikut)
    root.mainloop()


def tampilkan_header():
    print(f"\n{GARIS_TEBAL}")
    print("  KNIGHT'S TOUR 8x8 - GRAPH TRAVERSAL INTERAKTIF")
    print(GARIS_TEBAL)
    while True:
        print(f"  [{MENU_MULAI}] Mulai (input baris & kolom 1-8)")
        print(f"  [{MENU_KELUAR}] Keluar")
        print(GARIS_TIPIS)
        pilihan = input(f"Pilih [{MENU_MULAI}/{MENU_KELUAR}] (Enter = {MENU_MULAI}): ").strip()
        if pilihan in ("", MENU_MULAI):
            return MENU_MULAI
        if pilihan == MENU_KELUAR:
            return MENU_KELUAR
        print("Pilihan tidak valid. Masukkan 1 atau 2.\n")


def baca_koordinat():
    try:
        baris_awal = int(input("Masukkan letak baris posisi awal (1-8): ").strip())
        kolom_awal = int(input("Masukkan letak kolom posisi awal (1-8): ").strip())
    except ValueError:
        return None
    return baris_awal - SATU, kolom_awal - SATU


def main():
    done = False
    while not done:
        if tampilkan_header() == MENU_KELUAR:
            print("Terimakasih Sudah Menggunakan Program ini ^_^\n")
            return

        koordinat = baca_koordinat()
        print("Tunggu sebentar...\n")

        if koordinat is None:
            print("Input harus berupa angka 1 sampai 8!\n")
        else:
            x, y = koordinat
            if BATAS_BAWAH <= x < ukuran_papan and BATAS_BAWAH <= y < ukuran_papan:
                papan_open = cari_solusi(x, y, False)
                rute_open = ekstrak_rute(papan_open) if papan_open is not None else None
                if papan_open is not None:
                    print_papan()

                papan_closed = cari_solusi(x, y, True)
                rute_closed = ekstrak_rute(papan_closed) if papan_closed is not None else None
                if papan_closed is not None:
                    print_papan()

                if rute_open is not None and rute_closed is not None:
                    tampilkan_popup(rute_open, rute_closed)
                else:
                    print("Rute tidak ditemukan dalam batas percobaan.\n")
            else:
                print("Koordinat di luar batas papan!\n")

        while True:
            print("Apakah anda ingin mencoba posisi lain?")
            print("Ketik 'YA' atau 'TIDAK'")
            status = input().strip().upper()
            if status == "TIDAK":
                print("Terimakasih Sudah Menggunakan Program ini ^_^\n")
                done = True
                break
            if status != "YA":
                print("Jawaban tidak sesuai, tolong masukkan pilihan yang benar.")
            else:
                break


if __name__ == "__main__":
    main()
