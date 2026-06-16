"""
Module  : models/mahasiswa.py
Purpose : Derived class Mahasiswa yang mewarisi class Person (Inheritance)
"""

from models.person import Person


class Mahasiswa(Person):
    """
    Derived class dari Person.
    Menambahkan atribut NIM, jurusan, dan IPK.
    Mengimplementasikan enkapsulasi dengan getter/setter.
    Meng-override method display_info() (Polimorfisme).
    """

    def __init__(self, nim: str, nama: str, tanggal_lahir: str, jurusan: str, ipk: float):
        # Memanggil constructor parent class (Person)
        super().__init__(nama, tanggal_lahir)

        # Atribut tambahan Mahasiswa (private)
        self.__nim     = nim
        self.__jurusan = jurusan
        self.__ipk     = ipk

    # ── Getter & Setter ──────────────────────────────────────────────────────

    def get_nim(self) -> str:
        return self.__nim

    def set_nim(self, nim: str):
        self.__nim = nim

    def get_jurusan(self) -> str:
        return self.__jurusan

    def set_jurusan(self, jurusan: str):
        self.__jurusan = jurusan

    def get_ipk(self) -> float:
        return self.__ipk

    def set_ipk(self, ipk: float):
        self.__ipk = ipk

    # ── Override display_info() — Polimorfisme ────────────────────────────────

    def display_info(self) -> str:
        """
        Override method display_info() dari Person.
        Menampilkan detail lengkap data Mahasiswa.
        """
        return (
            f"  NIM            : {self.__nim}\n"
            f"  Nama           : {self._nama}\n"
            f"  Tanggal Lahir  : {self._tanggal_lahir}\n"
            f"  Jurusan        : {self.__jurusan}\n"
            f"  IPK            : {self.__ipk:.2f}"
        )

    def to_csv_row(self) -> str:
        """Mengonversi objek Mahasiswa menjadi satu baris CSV."""
        return f"{self.__nim},{self._nama},{self._tanggal_lahir},{self.__jurusan},{self.__ipk:.2f}"

    def __str__(self) -> str:
        return self.display_info()

    def __repr__(self) -> str:
        return f"Mahasiswa(nim={self.__nim}, nama={self._nama})"
