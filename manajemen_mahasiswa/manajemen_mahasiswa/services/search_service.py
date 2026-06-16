"""
Module  : services/search_service.py
Purpose : Algoritma pencarian data mahasiswa
          - Linear Search  : berdasarkan Nama  — O(N)
          - Binary Search  : berdasarkan NIM   — O(log N)
"""

from models.mahasiswa import Mahasiswa
from exceptions.custom_exceptions import StudentNotFoundException, EmptyDataException


# ── LINEAR SEARCH — by Nama ───────────────────────────────────────────────────

def linear_search_nama(koleksi: list, keyword: str) -> list:
    """
    Mencari mahasiswa berdasarkan nama menggunakan Linear Search.
    Cocok untuk data yang tidak terurut.

    Parameters : koleksi (list) — list berisi objek Mahasiswa
                 keyword (str)  — kata kunci nama yang dicari
    Returns    : list — daftar Mahasiswa yang namanya mengandung keyword
    Raises     : EmptyDataException       jika koleksi kosong
                 StudentNotFoundException jika tidak ditemukan
    """
    if not koleksi:
        raise EmptyDataException("Linear Search")

    hasil   = []
    langkah = 0
    keyword_lower = keyword.lower()

    print(f"\n  [🔍] Linear Search — mencari nama mengandung '{keyword}'...")

    # Periksa setiap elemen satu per satu dari awal hingga akhir — O(N)
    for mhs in koleksi:
        langkah += 1
        if keyword_lower in mhs.get_nama().lower():
            hasil.append(mhs)

    print(f"  [i] Total langkah diperiksa : {langkah} dari {len(koleksi)} data")

    if not hasil:
        raise StudentNotFoundException(keyword)

    print(f"  [✓] Ditemukan {len(hasil)} mahasiswa:\n")
    for m in hasil:
        print(m.display_info())
        print()

    return hasil


# ── BINARY SEARCH — by NIM ────────────────────────────────────────────────────

def binary_search_nim(koleksi: list, nim_target: str) -> Mahasiswa:
    """
    Mencari mahasiswa berdasarkan NIM menggunakan Binary Search.
    SYARAT: Data harus sudah diurutkan berdasarkan NIM terlebih dahulu.

    Parameters : koleksi    (list) — list berisi objek Mahasiswa (terurut by NIM)
                 nim_target (str)  — NIM yang dicari
    Returns    : Mahasiswa — objek yang ditemukan
    Raises     : EmptyDataException       jika koleksi kosong
                 StudentNotFoundException jika NIM tidak ditemukan
    """
    if not koleksi:
        raise EmptyDataException("Binary Search")

    # Urutkan dulu berdasarkan NIM (persiapan Binary Search)
    data_urut = sorted(koleksi, key=lambda m: m.get_nim())

    lo      = 0
    hi      = len(data_urut) - 1
    langkah = 0

    print(f"\n  [⚡] Binary Search — mencari NIM '{nim_target}'...")
    print(f"  [i] Data diurutkan dahulu. Total elemen: {len(data_urut)}\n")

    while lo <= hi:
        langkah += 1
        mid = (lo + hi) // 2
        nim_mid = data_urut[mid].get_nim()

        print(f"  Langkah {langkah}: lo={lo}, hi={hi}, mid={mid} → NIM[mid]={nim_mid}")

        if nim_mid == nim_target:
            print(f"\n  [✓] Ditemukan pada indeks {mid} dalam {langkah} langkah!\n")
            print(data_urut[mid].display_info())
            print()
            return data_urut[mid]
        elif nim_mid < nim_target:
            lo = mid + 1   # Cari ke bagian kanan
        else:
            hi = mid - 1   # Cari ke bagian kiri

    raise StudentNotFoundException(nim_target)
