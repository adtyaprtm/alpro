"""
Module  : utils/validator.py
Purpose : Validasi input menggunakan Regular Expression (Regex)
"""

import re


# ── Pola Regex sesuai spesifikasi FSD ────────────────────────────────────────

REGEX_NIM  = r'^\d{10}$'               # Tepat 10 digit angka
REGEX_NAMA = r'^[a-zA-Z\s]+$'          # Hanya huruf dan spasi
REGEX_IPK  = r'^([0-3](\.\d{1,2})?|4(\.0{1,2})?)$'  # 0.00 s.d. 4.00
REGEX_TGL  = r'^\d{2}-\d{2}-\d{4}$'   # Format DD-MM-YYYY


def validate_nim(nim: str) -> bool:
    """
    Memvalidasi format NIM.
    Parameters : nim (str) — NIM yang akan divalidasi
    Returns    : bool — True jika valid, False jika tidak
    """
    return bool(re.match(REGEX_NIM, nim.strip()))


def validate_nama(nama: str) -> bool:
    """
    Memvalidasi format nama (hanya huruf dan spasi).
    Parameters : nama (str) — Nama yang akan divalidasi
    Returns    : bool — True jika valid, False jika tidak
    """
    return bool(re.match(REGEX_NAMA, nama.strip()))


def validate_ipk(ipk: str) -> bool:
    """
    Memvalidasi format IPK (0.00 hingga 4.00).
    Parameters : ipk (str) — IPK yang akan divalidasi
    Returns    : bool — True jika valid, False jika tidak
    """
    return bool(re.match(REGEX_IPK, ipk.strip()))


def validate_tanggal(tgl: str) -> bool:
    """
    Memvalidasi format tanggal lahir (DD-MM-YYYY).
    Parameters : tgl (str) — Tanggal yang akan divalidasi
    Returns    : bool — True jika valid, False jika tidak
    """
    return bool(re.match(REGEX_TGL, tgl.strip()))


def input_valid(prompt: str, validator_fn, pesan_error: str) -> str:
    """
    Meminta input dari pengguna berulang kali hingga valid.
    Parameters : prompt      — teks yang ditampilkan ke pengguna
                 validator_fn — fungsi validasi yang digunakan
                 pesan_error  — pesan yang ditampilkan jika tidak valid
    Returns    : str — input yang sudah tervalidasi
    """
    while True:
        nilai = input(prompt).strip()
        if validator_fn(nilai):
            return nilai
        print(f"  [!] {pesan_error}")
