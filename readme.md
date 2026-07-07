# Playlist Lagu Sederhana dengan Singly Linked List

**Nama:** Uswatun Hasanah
**NIM:** 25110500030

## A. Penjelasan Singkat Program

Program ini merupakan implementasi struktur data **Singly Linked List**
untuk mengelola playlist lagu.

Setiap lagu direpresentasikan sebagai sebuah **node** yang memiliki
atribut: - `id` - `title` - `next` (pointer ke node berikutnya)

Fitur yang tersedia: 
1. Menambahkan lagu di awal atau di akhir playlist. 
2. Menghapus lagu berdasarkan ID. 
3. Mencari lagu berdasarkan ID. 
4. Menampilkan seluruh isi playlist. 
5. Menghitung jumlah lagu dalam playlist.

## B. Analisis Kompleksitas (Big-O)

### 1. Menambahkan Data

#### Tambah di Awal = O(1)

Node baru langsung dijadikan `head` tanpa traversal.

#### Tambah di Akhir = O(n)

Program melakukan traversal hingga node terakhir sebelum menambahkan
node baru.

### 2. Menghapus Data Berdasarkan ID = O(n)

Program melakukan traversal untuk mencari ID yang sesuai, kemudian
mengubah pointer agar node terhapus dari linked list.

### 3. Mencari Data Berdasarkan ID = O(n)

Program memeriksa node satu per satu mulai dari `head` hingga data
ditemukan atau mencapai akhir list.

### 4. Menampilkan Seluruh Data = O(n)

Program melakukan traversal dari `head` hingga node terakhir untuk
menampilkan seluruh lagu.

### 5. Menghitung Jumlah Node = O(n)

Program menghitung jumlah node dengan melakukan traversal dan menambah
counter pada setiap node.

## Kesimpulan

Implementasi **Singly Linked List** cocok digunakan untuk playlist lagu
karena memudahkan proses penambahan dan penghapusan data tanpa perlu
menggeser elemen seperti pada array. Namun, operasi pencarian,
penampilan data, dan perhitungan jumlah node tetap memerlukan traversal
sehingga memiliki kompleksitas **O(n)**.
