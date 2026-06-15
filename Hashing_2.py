import csv
import random


class HashTable:

    def __init__(self, size=250):
        self.size = size
        self.table = [None] * self.size

    def _hash_function(self, key):
        return key % self.size

    def insert(self, key, verbose=True):
        index = self._hash_function(key)
        original_index = index

        if verbose:
            print(
                f"\n[PROSES] Menghitung posisi: {key} % {self.size} = Indeks {index}"
            )

        # Linear Probing jika terjadi tabrakan
        while self.table[index] is not None:
            if self.table[index] == key:
                if verbose:
                    print(
                        f"[BATAL] Angka {key} sudah ada di tabel (Himpunan tidak boleh duplikat)."
                    )
                return False

            if self.table[index] == "DELETED":
                # Slot bekas hapus bisa dipakai kembali
                break

            if verbose:
                print(
                    f"  └─ [TABRAKAN!] Indeks {index} sudah terisi oleh {self.table[index]}."
                )
                print(
                    f"  └─ Mencari slot berikutnya: ({index} + 1) % {self.size} = Indeks {(index + 1) % self.size}"
                )

            index = (index + 1) % self.size
            if index == original_index:
                if verbose:
                    print("[ERROR] Hash Table Penuh!")
                return False

        self.table[index] = key
        if verbose:
            print(
                f"[SUKSES] Angka {key} resmi disimpan di -> INDEKS [{index}]\n"
            )
        return True

    def search(self, key):
        index = self._hash_function(key)
        original_index = index

        print(
            f"\n[CARI] Mencari {key}. Posisi awal seharusnya: {key} % {self.size} = Indeks {index}"
        )

        while self.table[index] is not None:
            if self.table[index] == key:
                print(
                    f"  └─ [KETEMU] Angka {key} ditemukan di INDEKS [{index}]"
                )
                return index

            print(
                f"  └─ Di indeks {index} isinya {self.table[index]}, bukan {key}. Geser ke indeks berikutnya..."
            )
            index = (index + 1) % self.size
            if index == original_index:
                break

        print(f"  └─ [TIDAK KETEMU] Bertemu slot kosong. Angka {key} tidak ada.")
        return -1

    def delete(self, key):
        print(f"\n[HAPUS] Memulai proses penghapusan untuk angka {key}...")
        index = self.search(key)
        if index != -1:
            # Menggunakan penanda DELETED agar rantai probing tidak putus
            self.table[index] = "DELETED"
            print(
                f"[SUKSES] Angka {key} di INDEKS [{index}] diubah menjadi 'DELETED'\n"
            )
            return True
        print(f"[GAGAL] Penghapusan batal karena angka tidak ada.\n")
        return False


# ==========================================
# GENERATE & LOAD DATA (Muted/Sengaja tidak ditampilkan prosesnya agar terminal tidak penuh di awal)
# ==========================================
def load_data_to_hash_table(hash_table, filename="data_numerik.csv"):
    try:
        with open(filename, mode="r") as file:
            reader = csv.reader(file)
            next(reader)
            count = 0
            for row in reader:
                # verbose=False saat startup agar tidak membanjiri layar dengan 100 data awal
                if hash_table.insert(int(row[0]), verbose=False):
                    count += 1
        print(
            f"\n[SYSTEM] Berhasil memuat {count} data acak dari CSV ke dalam Hash Table secara background."
        )
        print("[SYSTEM] Sistem siap digunakan untuk simulasi!\n")
    except FileNotFoundError:
        print(
            f"[ERROR] File {filename} tidak ditemukan. Pastikan file csv sudah ada."
        )


def main():
    filename = "data_numerik_250.csv"
    ht = HashTable(size=250)
    load_data_to_hash_table(ht, filename)

    while True:
        print("=========================================")
        print("      MENU SIMULASI LIVE HASH TABLE      ")
        print("=========================================")
        print("1. Input Data Baru (Lihat Proses Simpan)")
        print("2. Cari Data (Lihat Proses Probing/Cari)")
        print("3. Hapus Data (Lihat Mekanisme Delete)")
        print("4. Keluar Program")
        print("=========================================")

        pilihan = input("Pilih menu (1-4): ")

        if pilihan == "1":
            try:
                val = int(input("Masukkan angka baru untuk simulasi: "))
                ht.insert(val, verbose=True)
            except ValueError:
                print("-> Masukkan angka bulat!")

        elif pilihan == "2":
            try:
                val = int(input("Masukkan angka yang ingin dicari: "))
                ht.search(val)
            except ValueError:
                print("-> Masukkan angka bulat!")

        elif pilihan == "3":
            try:
                val = int(input("Masukkan angka yang ingin dihapus: "))
                ht.delete(val)
            except ValueError:
                print("-> Masukkan angka bulat!")

        elif pilihan == "4":
            print("Program diakhiri. Semoga sukses ujiannya!")
            break
        else:
            print("Pilihan salah, coba lagi.")
        input("\nTekan ENTER untuk melanjutkan...")


if __name__ == "__main__":
    main()