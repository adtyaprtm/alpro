"""
Module  : main.py
Purpose : Program utama — antarmuka CLI untuk Manajemen Data Mahasiswa
          Mengintegrasikan seluruh modul: CRUD, Search, Sort, Validasi, Exception
"""

from models.mahasiswa import Mahasiswa
from services.crud_service import (
    tambah_mahasiswa, tampilkan_semua, edit_mahasiswa,
    hapus_mahasiswa, simpan_ke_csv, muat_dari_csv
)
from services.search_service import linear_search_nama, binary_search_nim
from services.sort_service    import bubble_sort_ipk, merge_sort_nim
from utils.validator          import input_valid, validate_nim, validate_nama, validate_ipk, validate_tanggal
from exceptions.custom_exceptions import (
    StudentNotFoundException, DuplicateNIMException,
    DataFileNotFoundException, EmptyDataException
)

# ── Koleksi data mahasiswa di memori ─────────────────────────────────────────
koleksi: list = []


# ── HELPERS UI ────────────────────────────────────────────────────────────────

def garis(karakter="─", panjang=60):
    print(f"  {karakter * panjang}")

def judul(teks):
    print()
    garis("═")
    print(f"  {'  ' + teks}")
    garis("═")

def tekan_enter():
    input("\n  Tekan [Enter] untuk kembali ke menu...")

def konfirmasi(pesan: str) -> bool:
    jawab = input(f"\n  {pesan} (y/n): ").strip().lower()
    return jawab == 'y'


# ── MENU CRUD ─────────────────────────────────────────────────────────────────

def menu_tambah():
    judul("TAMBAH DATA MAHASISWA")
    try:
        nim  = input_valid("  NIM (10 digit)      : ", validate_nim,  "NIM harus tepat 10 digit angka.")
        nama = input_valid("  Nama Lengkap        : ", validate_nama, "Nama hanya boleh huruf dan spasi.")
        tgl  = input_valid("  Tgl Lahir (DD-MM-YYYY): ", validate_tanggal, "Format harus DD-MM-YYYY.")

        print("  Pilih Jurusan:")
        print("  1. Teknik Informatika")
        print("  2. Sistem Informasi")
        print("  3. Manajemen Informatika")
        print("  4. Ilmu Komputer")
        pil  = input("  Pilihan [1-4]: ").strip()
        jurusan_map = {"1":"Teknik Informatika","2":"Sistem Informasi","3":"Manajemen Informatika","4":"Ilmu Komputer"}
        jurusan = jurusan_map.get(pil, "Teknik Informatika")

        ipk_str = input_valid("  IPK (0.00 - 4.00)   : ", validate_ipk, "IPK harus antara 0.00 hingga 4.00.")

        mhs = Mahasiswa(nim, nama, tgl, jurusan, float(ipk_str))
        tambah_mahasiswa(koleksi, mhs)

    except DuplicateNIMException as e:
        print(f"\n  [!] {e}")
    except ValueError:
        print("\n  [!] Input tidak valid. Pastikan format IPK benar.")
    finally:
        tekan_enter()


def menu_tampilkan():
    judul("DAFTAR SEMUA MAHASISWA")
    try:
        tampilkan_semua(koleksi)
    except EmptyDataException as e:
        print(f"\n  [!] {e}")
    finally:
        tekan_enter()


def menu_edit():
    judul("EDIT DATA MAHASISWA")
    try:
        nim_target = input("  Masukkan NIM yang akan diedit : ").strip()
        if not validate_nim(nim_target):
            print("  [!] Format NIM tidak valid.")
            tekan_enter()
            return

        # Cari dulu untuk konfirmasi
        target = None
        for m in koleksi:
            if m.get_nim() == nim_target:
                target = m
                break
        if not target:
            raise StudentNotFoundException(nim_target)

        print(f"\n  Data saat ini:")
        print(target.display_info())
        print("\n  (Kosongkan untuk tidak mengubah field tersebut)")

        data_baru = {}
        nama_baru = input("  Nama baru        : ").strip()
        tgl_baru  = input("  Tgl Lahir baru   : ").strip()
        jrs_baru  = input("  Jurusan baru     : ").strip()
        ipk_baru  = input("  IPK baru         : ").strip()

        if nama_baru:
            if not validate_nama(nama_baru):
                print("  [!] Format nama tidak valid."); tekan_enter(); return
            data_baru["nama"] = nama_baru
        if tgl_baru:
            if not validate_tanggal(tgl_baru):
                print("  [!] Format tanggal tidak valid."); tekan_enter(); return
            data_baru["tanggal_lahir"] = tgl_baru
        if jrs_baru:
            data_baru["jurusan"] = jrs_baru
        if ipk_baru:
            if not validate_ipk(ipk_baru):
                print("  [!] Format IPK tidak valid."); tekan_enter(); return
            data_baru["ipk"] = float(ipk_baru)

        if not data_baru:
            print("\n  [i] Tidak ada perubahan.")
        else:
            edit_mahasiswa(koleksi, nim_target, data_baru)

    except StudentNotFoundException as e:
        print(f"\n  [!] {e}")
    except ValueError:
        print("\n  [!] Input tidak valid.")
    finally:
        tekan_enter()


def menu_hapus():
    judul("HAPUS DATA MAHASISWA")
    try:
        nim_target = input("  Masukkan NIM yang akan dihapus : ").strip()
        if not validate_nim(nim_target):
            print("  [!] Format NIM tidak valid.")
            tekan_enter()
            return

        # Tampilkan data dulu sebelum hapus
        for m in koleksi:
            if m.get_nim() == nim_target:
                print(f"\n  Data yang akan dihapus:")
                print(m.display_info())
                break
        else:
            raise StudentNotFoundException(nim_target)

        if konfirmasi("Yakin ingin menghapus data ini?"):
            hapus_mahasiswa(koleksi, nim_target)
        else:
            print("\n  [i] Penghapusan dibatalkan.")

    except StudentNotFoundException as e:
        print(f"\n  [!] {e}")
    finally:
        tekan_enter()


# ── MENU PENCARIAN ────────────────────────────────────────────────────────────

def menu_cari_nama():
    judul("LINEAR SEARCH — Cari berdasarkan Nama")
    try:
        keyword = input("  Masukkan nama yang dicari : ").strip()
        if not keyword:
            print("  [!] Keyword tidak boleh kosong.")
            return
        linear_search_nama(koleksi, keyword)
    except (StudentNotFoundException, EmptyDataException) as e:
        print(f"\n  [!] {e}")
    finally:
        tekan_enter()


def menu_cari_nim():
    judul("BINARY SEARCH — Cari berdasarkan NIM")
    try:
        nim = input("  Masukkan NIM yang dicari : ").strip()
        if not validate_nim(nim):
            print("  [!] Format NIM tidak valid (harus 10 digit).")
            tekan_enter()
            return
        binary_search_nim(koleksi, nim)
    except (StudentNotFoundException, EmptyDataException) as e:
        print(f"\n  [!] {e}")
    finally:
        tekan_enter()


# ── MENU PENGURUTAN ───────────────────────────────────────────────────────────

def menu_sort_ipk():
    judul("BUBBLE SORT — Urutkan berdasarkan IPK")
    print("  1. Ascending  (terendah → tertinggi)")
    print("  2. Descending (tertinggi → terendah)")
    pil = input("  Pilihan [1/2]: ").strip()
    try:
        asc = (pil != "2")
        bubble_sort_ipk(koleksi, ascending=asc)
        tampilkan_semua(koleksi)
    except EmptyDataException as e:
        print(f"\n  [!] {e}")
    finally:
        tekan_enter()


def menu_sort_nim():
    judul("MERGE SORT — Urutkan berdasarkan NIM")
    try:
        merge_sort_nim(koleksi)
        tampilkan_semua(koleksi)
    except EmptyDataException as e:
        print(f"\n  [!] {e}")
    finally:
        tekan_enter()


# ── MENU FILE I/O ─────────────────────────────────────────────────────────────

def menu_simpan():
    judul("SIMPAN DATA KE FILE CSV")
    try:
        simpan_ke_csv(koleksi)
    except EmptyDataException as e:
        print(f"\n  [!] {e}")
    finally:
        tekan_enter()


def menu_muat():
    judul("MUAT DATA DARI FILE CSV")
    try:
        data = muat_dari_csv()
        if data:
            if koleksi and not konfirmasi("Data di memori akan diganti. Lanjutkan?"):
                print("\n  [i] Dibatalkan.")
                tekan_enter()
                return
            koleksi.clear()
            koleksi.extend(data)
    except DataFileNotFoundException as e:
        print(f"\n  [!] {e}")
    finally:
        tekan_enter()


# ── MAIN MENU ─────────────────────────────────────────────────────────────────

def tampilkan_menu():
    print()
    garis("═")
    print("    SISTEM MANAJEMEN DATA MAHASISWA")
    print("     Universitas Pamulang — Teknik Informatika")
    garis("═")
    print(f"  Data di memori: {len(koleksi)} mahasiswa\n")
    print("  ── CRUD ──────────────────────────────")
    print("  1. Tambah Data Mahasiswa")
    print("  2. Tampilkan Semua Data")
    print("  3. Edit Data Mahasiswa")
    print("  4. Hapus Data Mahasiswa")
    print()
    print("  ── PENCARIAN ─────────────────────────")
    print("  5. Cari by Nama  (Linear Search)")
    print("  6. Cari by NIM   (Binary Search)")
    print()
    print("  ── PENGURUTAN ────────────────────────")
    print("  7. Urutkan by IPK  (Bubble Sort)")
    print("  8. Urutkan by NIM  (Merge Sort)")
    print()
    print("  ── FILE I/O ──────────────────────────")
    print("  9. Simpan ke CSV")
    print("  10. Muat dari CSV")
    print()
    print("  0. Keluar")
    garis()


def main():
    print("\n  Memuat data dari file CSV...")
    try:
        data = muat_dari_csv()
        koleksi.extend(data)
    except DataFileNotFoundException:
        print("  [i] File CSV belum ada. Mulai dengan data kosong.")

    while True:
        try:
            tampilkan_menu()
            pilihan = input("  Pilih menu : ").strip()

            menu_map = {
                "1": menu_tambah,
                "2": menu_tampilkan,
                "3": menu_edit,
                "4": menu_hapus,
                "5": menu_cari_nama,
                "6": menu_cari_nim,
                "7": menu_sort_ipk,
                "8": menu_sort_nim,
                "9": menu_simpan,
                "10": menu_muat,
            }

            if pilihan == "0":
                if konfirmasi("Simpan data sebelum keluar?"):
                    try:
                        simpan_ke_csv(koleksi)
                    except EmptyDataException:
                        pass
                print("\n  Sampai jumpa! \n")
                break
            elif pilihan in menu_map:
                menu_map[pilihan]()
            else:
                print("\n  [!] Pilihan tidak valid. Masukkan angka 0-10.")
                tekan_enter()

        except (KeyboardInterrupt, EOFError):
            print("\n\n  Program dihentikan.")
            break
        except Exception as e:
            # Catch-all: program tidak boleh crash
            print(f"\n  [!] Terjadi kesalahan tak terduga: {e}")
            tekan_enter()


if __name__ == "__main__":
    main()
