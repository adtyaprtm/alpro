"""
Module  : services/crud_service.py
Purpose : Operasi CRUD dan File I/O (save/load ke file CSV)
"""

import csv
import os
from models.mahasiswa import Mahasiswa
from exceptions.custom_exceptions import (
    StudentNotFoundException,
    DuplicateNIMException,
    DataFileNotFoundException,
    EmptyDataException
)

NAMA_FILE = "data_mahasiswa.csv"
HEADER_CSV = ["nim", "nama", "tanggal_lahir", "jurusan", "ipk"]


# ── CREATE ────────────────────────────────────────────────────────────────────

def tambah_mahasiswa(koleksi: list, mhs: Mahasiswa) -> None:
    """
    Menambahkan objek Mahasiswa baru ke dalam koleksi.
    Parameters : koleksi (list) — list berisi objek Mahasiswa
                 mhs (Mahasiswa) — objek yang akan ditambahkan
    Returns    : None
    Raises     : DuplicateNIMException jika NIM sudah ada
    """
    for m in koleksi:
        if m.get_nim() == mhs.get_nim():
            raise DuplicateNIMException(mhs.get_nim())
    koleksi.append(mhs)
    print(f"\n  [✓] Mahasiswa '{mhs.get_nama()}' berhasil ditambahkan.")


# ── READ ──────────────────────────────────────────────────────────────────────

def tampilkan_semua(koleksi: list) -> None:
    """
    Menampilkan seluruh data mahasiswa dalam format tabel.
    Parameters : koleksi (list) — list berisi objek Mahasiswa
    Returns    : None
    Raises     : EmptyDataException jika koleksi kosong
    """
    if not koleksi:
        raise EmptyDataException("Tampilkan Data")

    lebar = 100
    print("\n" + "=" * lebar)
    print(" DATA MAHASISWA ".center(lebar))
    print("=" * lebar)
    print(f"  {'No':<4} {'NIM':<13} {'Nama':<25} {'Tgl Lahir':<13} {'Jurusan':<25} {'IPK'}")
    print("-" * lebar)

    for i, m in enumerate(koleksi, 1):
        print(
            f"  {i:<4} {m.get_nim():<13} {m.get_nama():<25} "
            f"{m.get_tanggal_lahir():<13} {m.get_jurusan():<25} {m.get_ipk():.2f}"
        )

    print("=" * lebar)
    print(f"  Total: {len(koleksi)} mahasiswa\n")


# ── UPDATE ────────────────────────────────────────────────────────────────────

def edit_mahasiswa(koleksi: list, nim_target: str, data_baru: dict) -> None:
    """
    Mengubah data mahasiswa berdasarkan NIM menggunakan pointer (referensi objek).
    Parameters : koleksi    (list) — list berisi objek Mahasiswa
                 nim_target (str)  — NIM mahasiswa yang akan diedit
                 data_baru  (dict) — dictionary berisi field yang diubah
    Returns    : None
    Raises     : StudentNotFoundException jika NIM tidak ditemukan
    """
    for m in koleksi:
        if m.get_nim() == nim_target:
            # Update langsung ke referensi objek di memori (pointer)
            if "nama"          in data_baru: m.set_nama(data_baru["nama"])
            if "tanggal_lahir" in data_baru: m.set_tanggal_lahir(data_baru["tanggal_lahir"])
            if "jurusan"       in data_baru: m.set_jurusan(data_baru["jurusan"])
            if "ipk"           in data_baru: m.set_ipk(data_baru["ipk"])
            print(f"\n  [✓] Data mahasiswa NIM '{nim_target}' berhasil diperbarui.")
            return
    raise StudentNotFoundException(nim_target)


# ── DELETE ────────────────────────────────────────────────────────────────────

def hapus_mahasiswa(koleksi: list, nim_target: str) -> None:
    """
    Menghapus data mahasiswa dari koleksi berdasarkan NIM.
    Parameters : koleksi    (list) — list berisi objek Mahasiswa
                 nim_target (str)  — NIM mahasiswa yang akan dihapus
    Returns    : None
    Raises     : StudentNotFoundException jika NIM tidak ditemukan
    """
    for i, m in enumerate(koleksi):
        if m.get_nim() == nim_target:
            nama = m.get_nama()
            koleksi.pop(i)
            print(f"\n  [✓] Data mahasiswa '{nama}' (NIM: {nim_target}) berhasil dihapus.")
            return
    raise StudentNotFoundException(nim_target)


# ── FILE I/O — SAVE ───────────────────────────────────────────────────────────

def simpan_ke_csv(koleksi: list, filename: str = NAMA_FILE) -> None:
    """
    Mengekspor seluruh data koleksi Mahasiswa ke file CSV.
    Parameters : koleksi  (list) — list berisi objek Mahasiswa
                 filename (str)  — nama file output
    Returns    : None
    Raises     : EmptyDataException jika tidak ada data
    """
    if not koleksi:
        raise EmptyDataException("Simpan ke CSV")

    try:
        with open(filename, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(HEADER_CSV)
            for m in koleksi:
                writer.writerow([
                    m.get_nim(), m.get_nama(), m.get_tanggal_lahir(),
                    m.get_jurusan(), m.get_ipk()
                ])
        print(f"\n  [✓] Data berhasil disimpan ke '{filename}' ({len(koleksi)} record).")
    except IOError as e:
        print(f"\n  [!] Gagal menyimpan file: {e}")


# ── FILE I/O — LOAD ───────────────────────────────────────────────────────────

def muat_dari_csv(filename: str = NAMA_FILE) -> list:
    """
    Membaca data mahasiswa dari file CSV ke dalam memori.
    Parameters : filename (str) — nama file yang akan dibaca
    Returns    : list berisi objek Mahasiswa
    Raises     : DataFileNotFoundException jika file tidak ditemukan
    """
    if not os.path.exists(filename):
        raise DataFileNotFoundException(filename)

    koleksi = []
    try:
        with open(filename, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                mhs = Mahasiswa(
                    nim=row["nim"],
                    nama=row["nama"],
                    tanggal_lahir=row["tanggal_lahir"],
                    jurusan=row["jurusan"],
                    ipk=float(row["ipk"])
                )
                koleksi.append(mhs)
        print(f"  [✓] {len(koleksi)} data berhasil dimuat dari '{filename}'.")
    except (KeyError, ValueError) as e:
        print(f"  [!] Format file CSV tidak valid: {e}")

    return koleksi
