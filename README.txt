Manajemen Data Mahasiswa
=======================

Program ini adalah aplikasi baris perintah untuk mengelola data mahasiswa.
Fitur utama meliputi:
- Tambah data mahasiswa
- Tampilkan semua data
- Edit data mahasiswa
- Hapus data mahasiswa
- Cari data berdasarkan nama (Linear Search)
- Cari data berdasarkan NIM (Binary Search)
- Urutkan data berdasarkan IPK (Bubble Sort)
- Urutkan data berdasarkan NIM (Merge Sort)
- Simpan dan muat data dari file CSV

Struktur program:
- `manajemen_mahasiswa/manajemen_mahasiswa/main.py` : program utama dan menu
- `manajemen_mahasiswa/manajemen_mahasiswa/models/` : model Mahasiswa dan Person
- `manajemen_mahasiswa/manajemen_mahasiswa/services/` : layanan CRUD, pencarian, dan pengurutan
- `manajemen_mahasiswa/manajemen_mahasiswa/utils/validator.py` : validasi input
- `manajemen_mahasiswa/manajemen_mahasiswa/exceptions/custom_exceptions.py` : exception khusus
- `data_mahasiswa.csv` : file CSV untuk menyimpan data mahasiswa

Cara menjalankan:
1. Buka terminal di folder `manajemen_mahasiswa/manajemen_mahasiswa`
2. Jalankan perintah:
   `python main.py`
3. Ikuti pilihan menu yang muncul.

Catatan:
- Data akan dimuat otomatis dari `data_mahasiswa.csv` saat program dijalankan jika file ada.
- Jika file tidak ada, program akan mulai dengan data kosong.
- Data hanya disimpan ke CSV jika memilih menu simpan atau menyimpan sebelum keluar.

Validasi input:
- NIM harus 10 digit angka
- Nama hanya boleh berisi huruf dan spasi
- IPK harus antara 0.00 sampai 4.00
- Tanggal lahir format `DD-MM-YYYY`

Keterangan singkat tiap modul:
- `crud_service.py` : tambah, tampil, edit, hapus, simpan, muat
- `search_service.py` : pencarian linear berdasarkan nama dan binary berdasarkan NIM
- `sort_service.py` : pengurutan bubble sort berdasarkan IPK dan merge sort berdasarkan NIM
- `validator.py` : fungsi validasi input dengan regex

Semoga membantu.
