import random

ukuran_papan = 8
move_x = (2, 1, -1, -2, -2, -1, 1, 2)
move_y = (1, 2, 2, 1, -1, -2, -2, -1)
papan = [[0] * ukuran_papan for i in range(ukuran_papan)]
closed = False


def valid(x, y):
    return 0 <= x < ukuran_papan and 0 <= y < ukuran_papan and papan[x][y] == 0


def hitung_langkah(x, y):
    langkah = 0
    for i in range(ukuran_papan):
        if valid(x + move_x[i], y + move_y[i]):
            langkah += 1
    return langkah


def jalan(x, y, target_closed):
    global closed
    awal_x = x
    awal_y = y

    for i in range(ukuran_papan):
        for j in range(ukuran_papan):
            papan[i][j] = 0
    papan[x][y] = 1
    closed = False

    for nomor_langkah in range(2, ukuran_papan * ukuran_papan + 1):
        min_langkah = 9
        best_option = []

        for i in range(ukuran_papan):
            banyak_x = x + move_x[i]
            banyak_y = y + move_y[i]
            if valid(banyak_x, banyak_y):
                langkah = hitung_langkah(banyak_x, banyak_y)
                if langkah < min_langkah:
                    min_langkah = langkah
                    best_option = [i]
                elif langkah == min_langkah:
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


def print_papan():
    print(f"### KNIGHT'S TOUR ({'CLOSED' if closed else 'OPEN'} TOUR) ###")
    for i in range(ukuran_papan):
        for j in range(ukuran_papan):
            print(f"{papan[i][j]:3d}", end="")
        print()
    print()


def main():
    done = False
    while not done:
        print("=== Selamat Datang di Problem  KNIGHT'S TOUR ===\n")
        x = int(input("Masukkan letak baris posisi awal (1-8): "))
        y = int(input("Masukkan letak kolom posisi awal (1-8): "))
        print("Tunggu sebentar...\n")
        x -= 1
        y -= 1

        if 0 <= x < ukuran_papan and 0 <= y < ukuran_papan:
            while not jalan(x, y, False):
                pass
            print_papan()

            while not jalan(x, y, True):
                pass
            print_papan()
        else:
            print("Koordinat di luar batas papan!")

        while True:
            print(" Apakah anda ingin mencoba posisi lain?")
            print("Ketik 'YA' atau 'TIDAK'")
            status = input().strip()
            if status == "TIDAK":
                print("Terimakasih Sudah Menggunakan Program ini ^_^\n")
                return
            elif status != "YA" and status != "TIDAK":
                print("Jawaban tidak sesuai, tolong masukkan pilihan yang benar.")
            else:
                break


if __name__ == "__main__":
    main()
