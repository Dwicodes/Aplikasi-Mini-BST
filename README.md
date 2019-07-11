# 📙 Aplikasi Mini Binary Search Tree (BST)

Aplikasi mini ini dibuat sebagai **tugas mata kuliah Algoritma dan Pemrograman Tingkat Mahir**.
Tujuan dari aplikasi ini adalah menerapkan **struktur data tree**, khususnya **Binary Search Tree (BST)**, menggunakan bahasa **Python**, serta menampilkan **visualisasi pohon secara teks dan grafik** (PNG) dengan bantuan Graphviz.

---

## 🎯 Tujuan Proyek

✅ Mengimplementasikan **struktur data Tree**
✅ Memahami operasi dasar pada BST: *insert*, *search*, *delete*, *traversal*
✅ Menyimpan struktur BST ke file `.json`
✅ Menampilkan visualisasi struktur Tree dalam bentuk teks
✅ Mengekspor struktur Tree ke file gambar `.png` menggunakan Graphviz

---

## 📁 Struktur Folder

```
bst_app/
├── bst.py              # Kode utama BST dan operasi insert, search, delete, traversal
├── main.py             # Menu CLI (Command Line Interface)
├── tree_view.py        # Menampilkan visualisasi tree dalam bentuk teks
├── tree_graphviz.py    # Mengekspor tree ke file PNG (menggunakan Graphviz)
├── tree_data.json      # File otomatis untuk menyimpan struktur tree
└── README.md           # Dokumentasi proyek ini
```

---

## ⚙️ Fitur Aplikasi

* [x] Menu pilihan interaktif (CLI)
* [x] Tambah angka ke BST
* [x] Cari angka di BST
* [x] Hapus angka dari BST
* [x] Tampilkan traversal (Inorder, Preorder, Postorder)
* [x] Tampilkan struktur tree dalam bentuk teks
* [x] Simpan/muat data BST ke/dari file `.json`
* [x] Ekspor struktur tree ke `.png` menggunakan Graphviz

---

## ▶️ Cara Menjalankan

### 1. Clone repository

```bash
git clone https://github.com/username/bst_app.git
cd bst_app
```

### 2. Install dependency Python

```bash
pip install graphviz
```

### 3. Install aplikasi **Graphviz (software)**

* Download di: [https://graphviz.org/download/](https://graphviz.org/download/)
* Pastikan `dot` tersedia di PATH
* Cek versi Graphviz:

```bash
dot -V
```

### 4. Jalankan aplikasi

```bash
python main.py
```

---

## 📸 Contoh Output Visualisasi Teks

```
Root: 50
    L--- 30
        L--- 20
        R--- 40
    R--- 70
        R--- 90
```

---

## 📷 Contoh Output Gambar (PNG)

File `tree_output.png` akan dibuat otomatis jika memilih menu `6`.

![Contoh Tree Output](tree_output.png)

---

## 📦 File Penyimpanan Otomatis

* Semua data tree disimpan di file: `tree_data.json`
* Kamu tidak perlu membuat file ini sendiri — akan dibuat otomatis saat kamu insert data.

---

## 🧠 Konsep Algoritma yang Digunakan

* Struktur Data: **Tree (Binary Search Tree)**
* Metode: Rekursi
* Operasi:

  * *Insert node*
  * *Delete node (3 kasus: no child, 1 child, 2 children)*
  * *Search node*
  * *Traversal (Inorder, Preorder, Postorder)*
* Penyimpanan: Serialisasi ke file `.json`
* Visualisasi: Format teks & eksport ke gambar (`graphviz`)

---

## 📝 Keterangan Tugas

**Mata Kuliah**: Algoritma dan Pemrograman Tingkat Mahir
**Nama Mahasiswa**: *\Dwi Rahman Noor Haqi*
**Nim**: *\A11.2018.10921*
**Kelas**: *\A11.54206*

---

## 📜 Lisensi

Proyek ini dibuat untuk tujuan pembelajaran akademik.
Boleh digunakan, dimodifikasi, atau dikembangkan dengan tetap mencantumkan sumber.

---

## 🙏 Terima Kasih

Terima kasih telah membaca dokumentasi ini.
Silakan gunakan, pelajari, dan kembangkan!
