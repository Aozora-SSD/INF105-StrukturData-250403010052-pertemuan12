Nama    =Ari Dwi syahputra
NIM     =250403010052

Analisi 1

Binary Heap selalu berbentuk Complete Binary Tree, artinya setiap level terisi penuh dan level terakhir diisi berurutan dari kiri ke kanan, sehingga node bisa disimpan berurutan di array tanpa ada slot kosong. Karena susunannya teratur, posisi parent dan anak tidak perlu dicatat dengan pointer, cukup dihitung dari indeksnya.Cara ini lebih hemat memori dan aksesnya cepat,

### Tugas 1
![Hasil Tugas 1](png/TUGAS_1.png)

Analisi 2

Awal: [90, 80, 70, 30, 10, 60, 50]

Tambah 95: [90, 80, 70, 30, 10, 60, 50, 95]

Tukar dengan 30: [90, 80, 70, 95, 10, 60, 50, 30]

Tukar dengan 80: [90, 95, 70, 80, 10, 60, 50, 30]

Tukar dengan 90: [95, 90, 70, 80, 10, 60, 50, 30]

extract_max(), 30 pindah ke root: [30, 90, 70, 80, 10, 60, 50]

Tukar dengan 90: [90, 30, 70, 80, 10, 60, 50]

Tukar dengan 80: [90, 80, 70, 30, 10, 60, 50]

### Tugas 2
![Hasil Tugas 2](png/TUGAS_2.png)

Analisi 3

_counter menjaga tugas berprioritas sama keluar sesuai urutan masuk (FIFO). Tanpa itu, Python membandingkan nama tugas secara alfabetis, sehingga "Handle Memory Fault" akan mendahului "Interrupt Keyboard".

### Tugas 3
![Hasil Tugas 3](png/TUGAS_3.png)

##### Studi Kasus 

### Studi Kasus 1
![Hasil Studi_Kasus1](png/Studi_kasus1.png)

2.Jika Fajar di indeks 4: parent = (4 - 1) // 2 = 1, anak kiri = 2(4) + 1 = 9, anak kanan = 2(4) + 2 = 10. Heap hanya berisi 6 elemen (indeks 0 sampai 5), jadi indeks 9 dan 10 tidak ada dan Fajar tidak punya anak. Ini hanya pengandaian soal, karena pada tracing di atas Fajar berada di indeks 2.

Mengapa elemen terakhir dipindah ke indeks 0? Jika indeks 0 langsung dihapus lalu semua elemen digeser ke kiri, prosesnya butuh O(N) dan hubungan parent-anak jadi kacau, sehingga heap harus disusun ulang. Dengan memindahkan elemen terakhir ke indeks 0, bentuk complete binary tree tetap terjaga, dan cukup dilakukan sift-down sepanjang tinggi pohon, yaitu O(log N).


