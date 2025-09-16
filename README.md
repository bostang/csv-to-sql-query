# Konverter CSV ke SQL 🚀

## Contoh Penggunaan

![1758003936953](image/README/1758003936953.png)

- file input

```csv
id,nama,umur,jenis_kelamin
1,Bostang,22,Pria
2,Erika,54,Wanita
3,Troy,27,Pria
4,Ryu,1,Pria
```

- file output

```sql
-- INSERT INTO users
INSERT INTO [dbo].[users] ([id], [nama], [umur], [jenis_kelamin]) VALUES
('1', 'Bostang', '22', 'Pria'),
('2', 'Erika', '54', 'Wanita'),
('3', 'Troy', '27', 'Pria'),
('4', 'Ryu', '1', 'Pria');
```

## Deskripsi Proyek

Proyek ini adalah sebuah alat bantu berbasis Python yang dapat mengonversi data dari file CSV menjadi skrip `INSERT INTO` SQL. Dirancang dengan antarmuka pengguna grafis (GUI) yang sederhana, alat ini memungkinkan pengguna non-teknis untuk dengan mudah memindahkan data dari format spreadsheet ke database SQL tanpa perlu menulis kode secara manual.

## Fitur Utama

* **GUI Sederhana**: Antarmuka pengguna yang intuitif dibangun dengan `tkinter` untuk pengalaman yang mudah.
* **Deteksi Kolom Otomatis**: Secara otomatis membaca baris pertama file CSV sebagai nama kolom tabel database.
* **Penanganan Nilai Null**: Mengonversi nilai kosong (NaN) di CSV menjadi `NULL` dalam skrip SQL, memastikan integritas data.
* **Penyimpanan Otomatis**: Skrip SQL yang dihasilkan secara otomatis disimpan dalam folder `output/`.
* **Format SQL Universal**: Menghasilkan pernyataan `INSERT INTO` yang kompatibel dengan berbagai sistem manajemen database (seperti SQL Server, MySQL, dan PostgreSQL).

-----

## Persyaratan

Sebelum menjalankan skrip, pastikan Anda telah menginstal Python dan pustaka yang diperlukan.

* **Python**: Versi 3.6 atau lebih tinggi
* **Pustaka Python**:
  * `pandas`
  * `tkinter` (biasanya sudah termasuk dalam instalasi Python standar)

Anda dapat menginstal `pandas` melalui pip dengan perintah berikut:

```sh
pip install pandas
```

-----

## Cara Menggunakan

1. **Unduh Kode**: Simpan kode dari file `csv_to_sql_gui.py` ke komputer Anda.

2. **Jalankan Skrip**: Buka terminal atau command prompt, navigasi ke direktori tempat Anda menyimpan skrip, dan jalankan dengan perintah:

    ```sh
    python csv_to_sql_gui.py
    ```

3. **Gunakan GUI**:

      * Klik tombol **"Pilih File"** untuk mencari dan memilih file CSV Anda.
      * Masukkan nama tabel database yang sesuai di kolom **"Nama Tabel"**.
      * Klik tombol **"Generate SQL"**.

4. **Temukan Skrip SQL**: Skrip SQL yang dihasilkan akan disimpan di dalam folder baru bernama `output/` dengan nama file seperti `insert_[nama_tabel].sql`.

-----

## Mengemas Menjadi File yang Dapat Dieksekusi

Jika Anda ingin berbagi alat ini dengan orang lain tanpa meminta mereka menginstal Python atau pustaka tambahan, Anda dapat mengemasnya menjadi file yang dapat dieksekusi (`.exe` di Windows atau file biner lainnya).

## Menggunakan PyInstaller

1. **Instal PyInstaller**:

    ```sh
    pip install pyinstaller
    ```

2. **Bundel Program**: Jalankan salah satu perintah berikut di terminal Anda:

      * **Untuk menghasilkan satu file tunggal:**

        ```sh
        pyinstaller --onefile --windowed csv_to_sql_gui.py
        ```

      * **Untuk menghasilkan folder distribusi:**

        ```sh
        pyinstaller --windowed csv_to_sql_gui.py
        ```

3. **Temukan File Eksekusi**: File yang dapat dieksekusi akan berada di dalam folder `dist/`.

-----

### Kontribusi

Jika Anda memiliki ide untuk meningkatkan alat ini, jangan ragu untuk berkontribusi. Laporkan masalah atau kirim permintaan tarik (pull request) di repositori ini.
