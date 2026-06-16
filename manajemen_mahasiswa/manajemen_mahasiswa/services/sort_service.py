"""
Module  : services/sort_service.py
Purpose : Algoritma pengurutan data mahasiswa
          - Bubble Sort : berdasarkan IPK  — O(N²) worst, O(N) best
          - Merge Sort  : berdasarkan NIM  — O(N log N) selalu
"""

from exceptions.custom_exceptions import EmptyDataException


# ── BUBBLE SORT — by IPK ──────────────────────────────────────────────────────

def bubble_sort_ipk(koleksi: list, ascending: bool = True) -> list:
    """
    Mengurutkan data mahasiswa berdasarkan IPK menggunakan Bubble Sort.
    Membandingkan dua elemen bersebelahan secara berulang.

    Parameters : koleksi   (list) — list berisi objek Mahasiswa
                 ascending (bool) — True = naik, False = turun
    Returns    : list — koleksi yang sudah terurut
    Raises     : EmptyDataException jika koleksi kosong
    """
    if not koleksi:
        raise EmptyDataException("Bubble Sort")

    arr    = koleksi[:]   # Salin agar data asli tidak langsung berubah
    n      = len(arr)
    tukar  = 0
    arah   = "Ascending (terendah → tertinggi)" if ascending else "Descending (tertinggi → terendah)"

    print(f"\n  [🔃] Bubble Sort IPK — {arah}...")

    for i in range(n - 1):
        sudah_urut = True  # Optimasi: henti lebih awal jika sudah urut — best case O(N)
        for j in range(n - i - 1):
            kondisi = arr[j].get_ipk() > arr[j + 1].get_ipk() if ascending else arr[j].get_ipk() < arr[j + 1].get_ipk()
            if kondisi:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                tukar     += 1
                sudah_urut = False
        if sudah_urut:
            break

    print(f"  [i] Total penukaran (swap) : {tukar}")
    print(f"  [✓] Pengurutan selesai.\n")

    # Terapkan ke koleksi asli
    koleksi[:] = arr
    return koleksi


# ── MERGE SORT — by NIM ───────────────────────────────────────────────────────

def merge_sort_nim(koleksi: list) -> list:
    """
    Mengurutkan data mahasiswa berdasarkan NIM menggunakan Merge Sort.
    Menggunakan pendekatan divide and conquer — O(N log N).
    Wajib dijalankan sebelum Binary Search by NIM.

    Parameters : koleksi (list) — list berisi objek Mahasiswa
    Returns    : list — koleksi yang sudah terurut berdasarkan NIM
    Raises     : EmptyDataException jika koleksi kosong
    """
    if not koleksi:
        raise EmptyDataException("Merge Sort")

    print(f"\n  [🔀] Merge Sort NIM — divide and conquer O(N log N)...")
    hasil = _merge_sort_rekursif(koleksi[:])
    koleksi[:] = hasil

    print(f"  [✓] Data berhasil diurutkan berdasarkan NIM.\n")
    return koleksi


def _merge_sort_rekursif(arr: list) -> list:
    """
    Fungsi rekursif internal untuk Merge Sort.
    Parameters : arr (list) — sub-array yang akan diurutkan
    Returns    : list — sub-array yang sudah terurut
    """
    # Base case: array dengan 0 atau 1 elemen sudah terurut
    if len(arr) <= 1:
        return arr

    # Divide: bagi array menjadi dua bagian
    mid   = len(arr) // 2
    kiri  = _merge_sort_rekursif(arr[:mid])
    kanan = _merge_sort_rekursif(arr[mid:])

    # Conquer: gabungkan dua bagian yang sudah terurut
    return _merge(kiri, kanan)


def _merge(kiri: list, kanan: list) -> list:
    """
    Menggabungkan dua list terurut menjadi satu list terurut.
    Parameters : kiri  (list) — sub-array kiri
                 kanan (list) — sub-array kanan
    Returns    : list — hasil penggabungan yang terurut
    """
    hasil = []
    i = j = 0

    while i < len(kiri) and j < len(kanan):
        if kiri[i].get_nim() <= kanan[j].get_nim():
            hasil.append(kiri[i])
            i += 1
        else:
            hasil.append(kanan[j])
            j += 1

    # Tambahkan sisa elemen yang belum digabung
    hasil.extend(kiri[i:])
    hasil.extend(kanan[j:])
    return hasil
