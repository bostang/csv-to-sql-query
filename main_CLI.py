import pandas as pd
import os

def escape_sql_string(s):
    """
    Mengubah tanda kutip tunggal ('') dalam string menjadi tanda kutip ganda (''') untuk format SQL.
    """
    if isinstance(s, str):
        return s.replace("'", "''")
    return s

def csv_to_sql_insert():
    """
    Mengonversi file CSV ke skrip SQL INSERT INTO berdasarkan input pengguna.
    """
    try:
        # Meminta input dari pengguna untuk jalur file dan nama tabel
        input_csv_file = input("Masukkan jalur file CSV (misal: data/test_tables.csv): ")
        table_name = input("Masukkan nama tabel database (misal: users): ")
        
        # Tentukan nama file output secara otomatis
        output_sql_file = f"output/insert_{table_name}.sql"
        
        print(f"\nMembaca file '{input_csv_file}'...")
        
        # Membaca file CSV
        df = pd.read_csv(input_csv_file, encoding='utf-8')

        # Dapatkan nama kolom dari file CSV
        columns = df.columns.tolist()
        
        # Buat pernyataan SQL
        sql_statements = []
        sql_statements.append(f'-- INSERT INTO {table_name}')
        sql_statements.append(f'INSERT INTO [dbo].[{table_name}] ({", ".join([f"[{col}]" for col in columns])}) VALUES')

        rows_to_insert = []
        for _, row in df.iterrows():
            # Mengonversi nilai baris menjadi format string SQL yang sesuai
            values = []
            for val in row.values:
                # Periksa jika nilainya adalah NaN (Not a Number), yang biasanya mewakili nilai kosong
                if pd.isna(val):
                    values.append('NULL')
                else:
                    values.append(f"'{escape_sql_string(str(val))}'")
            
            rows_to_insert.append(f"({', '.join(values)})")

        # Gabungkan semua baris dan tambahkan titik koma
        sql_statements.append(',\n'.join(rows_to_insert) + ';')
        full_sql_script = '\n'.join(sql_statements)

        # Tulis skrip SQL ke file
        with open(output_sql_file, 'w', encoding='utf-8') as f:
            f.write(full_sql_script)

        print(f"Berhasil! Skrip SQL telah disimpan ke '{output_sql_file}'")

    except FileNotFoundError:
        print(f"Error: File CSV '{input_csv_file}' tidak ditemukan.")
    except Exception as e:
        print(f"Terjadi kesalahan: {e}")

# Jalankan fungsi utama
if __name__ == "__main__":
    csv_to_sql_insert()