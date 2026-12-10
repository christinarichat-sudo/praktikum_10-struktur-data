LAPORAN PRAKTIKUM 10

BINARY SEARCH TREE (BST), AVL TREE, DAN UNIT TESTING

A. IDENTITAS MAHASISWA

- Nama: Christian Richard Tanggela
- NIM: 250403010025
- Kelas: B
- Program Studi: Teknik Informatika
- Mata Kuliah: Struktur Data
- Praktikum: 10

---

B. TUJUAN PRAKTIKUM

Praktikum 10 bertujuan untuk memahami dan mengimplementasikan struktur data Binary Search Tree (BST), operasi penyisipan, pencarian, penghapusan, pengukuran tinggi pohon, perhitungan Balance Factor, serta simulasi rotasi AVL.

Selain itu, praktikum ini bertujuan untuk menguji kebenaran program menggunakan library "unittest" dan mengunggah hasil pekerjaan ke GitHub.

---

C. STRUKTUR FOLDER PRAKTIKUM

Susunan folder Praktikum 10 yang digunakan dalam Visual Studio Code:

pertemuan_10/
│
├── __pycache__/
│
├── screenshot/
│   ├── tugas 1.png
│   ├── tugas 2.png
│   ├── tugas 3.png
│   ├── lanjutan 3.png
│   ├── lanjutan 3_1.png
│   └── test_praktikum_10.png
│
├── praktikum_10.py
├── test_praktikum_10.py
└── README.md

Keterangan:

- "__pycache__/": Folder otomatis yang dibuat Python.
- "screenshot/": Tempat menyimpan seluruh bukti hasil pengerjaan.
- "praktikum_10.py": Program utama implementasi BST dan simulasi rotasi AVL.
- "test_praktikum_10.py": Program pengujian otomatis menggunakan unittest.
- "README.md": Dokumentasi hasil praktikum dan jawaban analisis.

---

D. HASIL PENGERJAAN PRAKTIKUM

1. TUGAS 1: KONSTRUKSI DASAR BINARY SEARCH TREE

Pada tugas pertama dilakukan implementasi struktur data Binary Search Tree menggunakan kelas "BSTNode" dan "BinarySearchTree".

Metode yang dibuat meliputi:

- "insert()": Memasukkan data ke dalam BST.
- "_insert_recursive()": Proses penyisipan secara rekursif.
- "search()": Mencari data dalam BST.
- "_search_recursive()": Proses pencarian secara rekursif.
- "inorder_traversal()": Menampilkan data secara berurutan.
- "_inorder_recursive()": Melakukan traversal secara rekursif.

Data yang dimasukkan:

[50, 30, 70, 20, 40, 60, 80]

Hasil Inorder Traversal:

[20, 30, 40, 50, 60, 70, 80]

Pengujian pencarian:

Pencarian 40: True
Pencarian 99: False

Kesimpulan Tugas 1:

Inorder Traversal menghasilkan urutan data dari nilai terkecil hingga terbesar karena mengikuti aturan Binary Search Tree, yaitu subtree kiri, node induk, kemudian subtree kanan.

DOKUMENTASI SCREENSHOT TUGAS 1

### Dokumentasi Screenshot Tugas 1

Klik gambar untuk membuka ukuran lebih besar.

[![Hasil Tugas 1](screenshot/tugas%201.png)](screenshot/tugas%201.png)



---

2. TUGAS 2: IMPLEMENTASI OPERASI PENGHAPUSAN (DELETE)

Pada tugas kedua dilakukan implementasi operasi penghapusan data pada Binary Search Tree.

Metode yang ditambahkan:

- "_find_min_node()": Mencari node dengan nilai terkecil.
- "delete()": Menghapus node berdasarkan kunci.
- "_delete_recursive()": Melakukan penghapusan secara rekursif.

Terdapat tiga kasus penghapusan:

Kasus 1: Node tanpa anak (Leaf Node)

Node yang tidak memiliki anak dapat langsung dihapus.

Contoh: Menghapus angka 20.

Kasus 2: Node dengan satu anak

Node dihapus dan posisinya digantikan oleh anak yang dimilikinya.

Contoh: Menghapus angka 30 setelah angka 20 dihapus.

Kasus 3: Node dengan dua anak

Penghapusan dilakukan dengan mencari Inorder Successor, yaitu nilai terkecil pada subtree kanan.

Contoh: Menghapus angka 70.

Hasil pengujian:

Data awal:
[20, 30, 40, 50, 60, 70, 80]

Hapus 20:
[30, 40, 50, 60, 70, 80]

Hapus 30:
[40, 50, 60, 70, 80]

Hapus 70:
[40, 50, 60, 80]

Kesimpulan Tugas 2:

Operasi penghapusan pada BST dapat dilakukan melalui tiga kasus. Penggunaan Inorder Successor membantu mempertahankan aturan pengurutan BST setelah node dengan dua anak dihapus.

DOKUMENTASI SCREENSHOT TUGAS 2

Klik gambar untuk membuka ukuran lebih besar.

### Dokumentasi Screenshot Tugas 2

[![Hasil Tugas 2](screenshot/tugas%202.png)](screenshot/tugas%202.png)

---

3. TUGAS 3: EKSPERIMEN DEGRADASI PERFORMA DAN SIMULASI ROTASI AVL

Pada tugas ketiga dilakukan pengukuran tinggi pohon dan Balance Factor untuk membandingkan BST yang seimbang dengan BST yang tidak seimbang.

Metode yang ditambahkan:

- "get_height()": Menghitung tinggi pohon.
- "get_balance_factor()": Menghitung Balance Factor.
- "right_rotate()": Melakukan rotasi ke kanan.
- "left_rotate()": Melakukan rotasi ke kiri.

Eksperimen 1: Balanced BST

Data yang digunakan:

[40, 20, 60, 10, 30, 50, 70]

Hasil:

Tinggi Pohon: 2
Balance Factor Root: 0

Eksperimen 2: Skewed BST

Data yang digunakan:

[10, 20, 30, 40, 50, 60, 70]

Hasil:

Tinggi Pohon: 6
Balance Factor Root: -6

Dokumentasi Balanced BST dan Skewed BST

Klik gambar untuk memperbesar hasil.

### Dokumentasi Screenshot Tugas 3

[![Hasil Tugas 3](screenshot/tugas%203.png)](screenshot/tugas%203.png)

Eksperimen 3: Simulasi Rotasi AVL


### Dokumentasi Rotasi AVL

[![Hasil Rotasi AVL](screenshot/lanjutan%203.png)](screenshot/lanjutan%203.png)

[![Hasil Lanjutan Rotasi AVL](screenshot/lanjutan%203_1.png)](screenshot/lanjutan%203_1.png)

Rotasi dilakukan untuk memperlihatkan perubahan struktur pohon.

Hasil sebelum rotasi:

Tinggi Sebelum Rotasi: 6
Balance Factor Sebelum Rotasi: -6

Hasil sesudah Left Rotation:

Tinggi Sesudah Rotasi: 5
Balance Factor Sesudah Rotasi: -4

Inorder setelah rotasi:

[10, 20, 30, 40, 50, 60, 70]

Dokumentasi Proses Rotasi AVL

Klik gambar untuk melihat hasil.

""Screenshot Rotasi AVL 1" (screenshot/lanjutan%203.png)" (screenshot/lanjutan%203.png)

""Screenshot Rotasi AVL 2" (screenshot/lanjutan%203_1.png)" (screenshot/lanjutan%203_1.png)

Kesimpulan Tugas 3:

Balanced BST memiliki tinggi pohon yang lebih rendah dibandingkan Skewed BST. Rotasi AVL dapat mengubah struktur pohon dan mengurangi tinggi pohon sehingga proses pencarian dapat menjadi lebih efisien.

Satu kali rotasi belum tentu menghasilkan pohon yang sepenuhnya seimbang.

---

4. TUGAS 4: PENGUJIAN OTOMATIS (UNIT TESTING)

Pada tugas keempat dilakukan pengujian otomatis menggunakan library "unittest" dari Python.

File pengujian:

test_praktikum_10.py

Pengujian mencakup:

1. Pengujian Insert dan Inorder Traversal.
2. Pengujian Search.
3. Pengujian tiga kasus Delete.
4. Pengujian tinggi pohon dan Balance Factor.
5. Pengujian rotasi AVL Left Rotation dan Right Rotation.

Perintah menjalankan pengujian:

python -m unittest test_praktikum_10.py

Hasil pengujian yang diperoleh:

.....
----------------------------------------------------------------------
Ran 5 tests in 0.001s

OK

Keterangan:

Hasil "OK" menunjukkan bahwa kelima kelompok pengujian berhasil dijalankan tanpa kesalahan.

DOKUMENTASI SCREENSHOT TUGAS 4

Klik gambar untuk membuka hasil Unit Testing.

### Dokumentasi Screenshot Tugas 4

[![Hasil Unit Testing](screenshot/test_praktikum_10.png)](screenshot/test_praktikum_10.png)

---

E. JAWABAN PERTANYAAN ANALISIS

Pertanyaan Analisis 1

Mengapa operasi Inorder Traversal pada struktur Binary Search Tree selalu menghasilkan urutan elemen dari kecil ke besar (ascending), terlepas dari bagaimana urutan data pertama kali disisipkan?

Jawaban:

Operasi Inorder Traversal menghasilkan urutan data dari kecil ke besar karena Binary Search Tree memiliki aturan bahwa nilai pada subtree kiri lebih kecil daripada node induknya, sedangkan nilai pada subtree kanan lebih besar daripada node induknya.

Proses Inorder Traversal dilakukan dengan urutan:

1. Mengunjungi subtree kiri.
2. Mengunjungi node induk.
3. Mengunjungi subtree kanan.

Dengan mengikuti urutan tersebut, data akan ditampilkan secara ascending. Urutan penyisipan hanya memengaruhi bentuk pohon, bukan aturan pengurutan Inorder Traversal.

Pertanyaan Analisis 2

Pada kasus penghapusan simpul dengan dua anak, kita dapat menggunakan Inorder Successor maupun Inorder Predecessor. Di manakah letak Inorder Predecessor tersebut dan mengapa penggantian dengan salah satu dari keduanya tetap menjaga validitas BST?

Jawaban:

Inorder Predecessor merupakan nilai terbesar pada subtree kiri dari node yang akan dihapus.

Sedangkan Inorder Successor merupakan nilai terkecil pada subtree kanan.

Keduanya dapat digunakan sebagai pengganti karena Inorder Predecessor selalu lebih kecil daripada node induk dan lebih besar daripada nilai lain di subtree kiri. Inorder Successor juga selalu lebih besar daripada node induk dan lebih kecil daripada nilai lain di subtree kanan.

Oleh karena itu, penggantian menggunakan salah satu dari keduanya tetap mempertahankan aturan pengurutan Binary Search Tree.

Pertanyaan Analisis 3

Mengapa pustaka standar modern seperti std::map di C++ dan TreeMap di Java lebih memilih menggunakan Red-Black Tree dibandingkan AVL Tree, meskipun pencarian pada AVL Tree sedikit lebih cepat?

Jawaban:

Red-Black Tree lebih banyak digunakan pada pustaka standar seperti "std::map" di C++ dan "TreeMap" di Java karena memiliki keseimbangan antara kecepatan pencarian, penyisipan, dan penghapusan data.

AVL Tree memiliki keseimbangan yang lebih ketat sehingga proses pencarian biasanya lebih cepat. Namun, ketika terjadi penyisipan atau penghapusan, AVL Tree dapat membutuhkan lebih banyak proses penyeimbangan dan rotasi.

Sementara itu, Red-Black Tree memiliki aturan keseimbangan yang lebih fleksibel sehingga proses penyisipan dan penghapusan cenderung membutuhkan lebih sedikit rotasi.

Keduanya memiliki kompleksitas operasi pencarian, penyisipan, dan penghapusan sebesar O(log N).

Kesimpulan:

Red-Black Tree dipilih karena memberikan performa yang seimbang untuk berbagai operasi, sedangkan AVL Tree lebih cocok ketika frekuensi pencarian lebih dominan.

---

F. KESIMPULAN AKHIR PRAKTIKUM

Berdasarkan seluruh kegiatan Praktikum 10, dapat disimpulkan bahwa Binary Search Tree merupakan struktur data yang dapat digunakan untuk menyimpan dan mengelola data secara terurut.

Operasi Insert, Search, Inorder Traversal, dan Delete dapat dilakukan dengan memanfaatkan aturan BST.

Eksperimen Balanced BST dan Skewed BST menunjukkan bahwa keseimbangan struktur pohon berpengaruh terhadap tinggi pohon dan efisiensi pencarian.

Simulasi rotasi AVL menunjukkan bagaimana perubahan struktur pohon dapat membantu mengurangi ketidakseimbangan.

Pengujian otomatis menggunakan unittest juga membantu memastikan bahwa operasi BST dan rotasi AVL berjalan sesuai dengan skenario pengujian.

---

G. DAFTAR DOKUMENTASI SCREENSHOT

Seluruh bukti hasil pengerjaan disimpan di folder "screenshot/" dan ditampilkan langsung pada bagian tugas masing-masing.

Urutan dokumentasi:

1. "tugas 1.png" – Konstruksi Dasar BST.
2. "tugas 2.png" – Operasi Penghapusan BST.
3. "tugas 3.png" – Balanced BST dan Skewed BST.
4. "lanjutan 3.png" – Simulasi Rotasi AVL.
5. "lanjutan 3_1.png" – Lanjutan hasil Rotasi AVL.
6. "test_praktikum_10.png" – Pengujian Otomatis.

---

H. PENGUNGGAHAN KE GITHUB

Langkah-langkah pengunggahan:

1. Pastikan seluruh file praktikum sudah tersimpan di dalam folder "pertemuan_10".
2. Pastikan file "praktikum_10.py", "test_praktikum_10.py", dan "README.md" tersedia.
3. Pastikan seluruh screenshot berada di dalam folder "screenshot".
4. Buka folder proyek melalui Visual Studio Code.
5. Hubungkan folder proyek dengan repository GitHub.
6. Lakukan commit terhadap seluruh perubahan.
7. Push proyek ke repository GitHub.
8. Salin URL repository untuk dikumpulkan melalui SPADA.

Catatan: Folder "__pycache__" dibuat otomatis oleh Python dan tidak wajib dimasukkan ke repository GitHub. File "desktop.ini" juga tidak diperlukan dalam dokumentasi praktikum.

---

AKHIR DOKUMENTASI PRAKTIKUM 10