"""
Module  : exceptions/custom_exceptions.py
Purpose : Kumpulan custom exception untuk penanganan error spesifik
"""


class StudentNotFoundException(Exception):
    """
    Exception yang dilempar ketika mahasiswa dengan NIM/Nama tertentu
    tidak ditemukan dalam koleksi data.
    """
    def __init__(self, identifier: str):
        self.identifier = identifier
        super().__init__(f"Mahasiswa dengan identifier '{identifier}' tidak ditemukan.")


class DuplicateNIMException(Exception):
    """
    Exception yang dilempar ketika NIM yang dimasukkan sudah terdaftar.
    """
    def __init__(self, nim: str):
        self.nim = nim
        super().__init__(f"NIM '{nim}' sudah terdaftar dalam sistem.")


class InvalidIPKException(Exception):
    """
    Exception yang dilempar ketika nilai IPK tidak valid (di luar 0.00-4.00).
    """
    def __init__(self, nilai: str):
        self.nilai = nilai
        super().__init__(f"Nilai IPK '{nilai}' tidak valid. IPK harus antara 0.00 hingga 4.00.")


class DataFileNotFoundException(Exception):
    """
    Exception yang dilempar ketika file CSV database tidak ditemukan
    saat proses load data.
    """
    def __init__(self, filename: str):
        self.filename = filename
        super().__init__(f"File database '{filename}' tidak ditemukan.")


class EmptyDataException(Exception):
    """
    Exception yang dilempar ketika operasi dilakukan pada koleksi data kosong.
    """
    def __init__(self, operasi: str):
        self.operasi = operasi
        super().__init__(f"Tidak dapat melakukan '{operasi}': data mahasiswa masih kosong.")
