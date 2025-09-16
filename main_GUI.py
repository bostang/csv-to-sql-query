import pandas as pd
import os
import tkinter as tk
from tkinter import filedialog, messagebox

def escape_sql_string(s):
    """
    Mengubah tanda kutip tunggal ('') dalam string menjadi tanda kutip ganda (''') untuk format SQL.
    """
    if isinstance(s, str):
        return s.replace("'", "''")
    return s

def generate_sql_from_csv(input_csv_file, table_name, output_folder='output'):
    """
    Mengonversi file CSV ke skrip SQL INSERT INTO.
    """
    try:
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
            values = []
            for val in row.values:
                if pd.isna(val):
                    values.append('NULL')
                else:
                    values.append(f"'{escape_sql_string(str(val))}'")
            rows_to_insert.append(f"({', '.join(values)})")

        sql_statements.append(',\n'.join(rows_to_insert) + ';')
        full_sql_script = '\n'.join(sql_statements)
        
        # Pastikan direktori output ada
        if not os.path.exists(output_folder):
            os.makedirs(output_folder)
            
        output_sql_file = os.path.join(output_folder, f"insert_{table_name}.sql")
        
        # Tulis skrip SQL ke file
        with open(output_sql_file, 'w', encoding='utf-8') as f:
            f.write(full_sql_script)

        return f"Berhasil! Skrip SQL telah disimpan ke '{output_sql_file}'"

    except FileNotFoundError:
        return f"Error: File CSV '{input_csv_file}' tidak ditemukan."
    except Exception as e:
        return f"Terjadi kesalahan: {e}"

def browse_file():
    """Membuka dialog file untuk memilih file CSV."""
    filename = filedialog.askopenfilename(
        title="Pilih File CSV",
        filetypes=[("CSV files", "*.csv")]
    )
    if filename:
        csv_file_path.set(filename)

def on_generate():
    """Fungsi yang dipanggil saat tombol 'Generate SQL' diklik."""
    input_file = csv_file_path.get()
    table = table_name_var.get()

    if not input_file or not table:
        messagebox.showerror("Input Invalid", "Mohon pilih file CSV dan masukkan nama tabel.")
        return

    result = generate_sql_from_csv(input_file, table)
    messagebox.showinfo("Status", result)

# --- Pengaturan GUI Utama ---
root = tk.Tk()
root.title("Konverter CSV ke SQL")

# Mengatur variabel untuk input
csv_file_path = tk.StringVar()
table_name_var = tk.StringVar()

# Frame untuk input
input_frame = tk.Frame(root, padx=10, pady=10)
input_frame.pack(padx=10, pady=10)

# Input untuk File CSV
tk.Label(input_frame, text="File CSV:").grid(row=0, column=0, sticky='w', pady=5)
entry_csv = tk.Entry(input_frame, textvariable=csv_file_path, width=40)
entry_csv.grid(row=0, column=1, padx=5, pady=5)
button_browse = tk.Button(input_frame, text="Pilih File", command=browse_file)
button_browse.grid(row=0, column=2, padx=5, pady=5)

# Input untuk Nama Tabel
tk.Label(input_frame, text="Nama Tabel:").grid(row=1, column=0, sticky='w', pady=5)
entry_table = tk.Entry(input_frame, textvariable=table_name_var, width=40)
entry_table.grid(row=1, column=1, padx=5, pady=5)

# Tombol untuk menghasilkan SQL
button_generate = tk.Button(root, text="Generate SQL", command=on_generate)
button_generate.pack(pady=10)

# Jalankan loop GUI
root.mainloop()