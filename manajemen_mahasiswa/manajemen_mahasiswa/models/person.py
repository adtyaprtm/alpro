"""
Module  : models/person.py
Purpose : Base class Person sebagai parent class
"""


class Person:
    """
    Base class yang merepresentasikan data umum seorang individu.
    Atribut bersifat protected agar hanya bisa diakses lewat getter/setter.
    """

    def __init__(self, nama: str, tanggal_lahir: str):
        self._nama = nama
        self._tanggal_lahir = tanggal_lahir

    # ── Getter & Setter ──────────────────────────────────────────────────────

    def get_nama(self) -> str:
        return self._nama

    def set_nama(self, nama: str):
        self._nama = nama

    def get_tanggal_lahir(self) -> str:
        return self._tanggal_lahir

    def set_tanggal_lahir(self, tanggal_lahir: str):
        self._tanggal_lahir = tanggal_lahir

    # ── Virtual Method (akan di-override oleh subclass) ──────────────────────

    def display_info(self) -> str:
        """
        Menampilkan informasi dasar Person.
        Method ini di-override oleh class Mahasiswa (Polimorfisme).
        """
        return (
            f"  Nama           : {self._nama}\n"
            f"  Tanggal Lahir  : {self._tanggal_lahir}"
        )

    def __str__(self) -> str:
        return self.display_info()
