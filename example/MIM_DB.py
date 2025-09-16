# contoh script spesifik untuk database MIM

import pandas as pd
import os

# Define the output SQL file name
output_sql_file = 'output/insert_data.sql'

def escape_sql_string(s):
    """Escapes single quotes in a string for SQL."""
    if isinstance(s, str):
        return s.replace("'", "''")
    return s

def generate_insert_statements_for_apps(df):
    """Generates INSERT statements for the 'apps' table."""
    sql_statements = []
    sql_statements.append('-- INSERT INTO dbo.apps')
    sql_statements.append('INSERT INTO [dbo].[apps] ([application_id], [nama_aplikasi], [deskripsi_singkat], [business_owner], [system_owner], [criticality], [touch_point], [fo_mo_bo], [pengembang], [status], [customer_facing], [status_ARIS], [remarks], [param_rep_cust]) VALUES')

    rows_to_insert = []
    for _, row in df.iterrows():
        # Handle potential NaN values
        values = [
            f"'{escape_sql_string(row['application_id'])}'",
            f"'{escape_sql_string(row['nama_aplikasi'])}'",
            f"'{escape_sql_string(row.get('deskripsi_singkat', ''))}'",
            f"'{escape_sql_string(row.get('business_owner', ''))}'",
            f"'{escape_sql_string(row.get('system_owner', ''))}'",
            f"'{escape_sql_string(row.get('criticality', ''))}'",
            f"'{escape_sql_string(row.get('touch_point', ''))}'",
            f"'{escape_sql_string(row.get('fo_mo_bo', ''))}'",
            f"'{escape_sql_string(row.get('pengembang', ''))}'",
            f"'{escape_sql_string(row.get('status', ''))}'",
            f"'{escape_sql_string(row.get('customer_facing', ''))}'",
            f"'{escape_sql_string(row.get('status_ARIS', ''))}'",
            f"'{escape_sql_string(row.get('remarks', ''))}'",
            str(row.get('param_rep_cust', 'NULL'))
        ]
        
        # Replace 'nan' string with NULL
        values = [v.replace("'nan'", "NULL").replace("nan", "NULL") for v in values]
        rows_to_insert.append(f"({', '.join(values)})")

    # Join with comma and add semicolon at the end
    sql_statements.append(',\n'.join(rows_to_insert) + ';')
    return '\n'.join(sql_statements)

def generate_insert_statements_for_pics(df):
    """Generates INSERT statements for the 'pics' table."""
    sql_statements = []
    sql_statements.append('\n\n-- INSERT INTO dbo.pics')
    sql_statements.append('INSERT INTO [dbo].[pics] ([nama], [role], [jabatan], [no_telp], [email], [entity], [grup], [rubrik], [npp]) VALUES')

    rows_to_insert = []
    for _, row in df.iterrows():
        values = [
            f"'{escape_sql_string(row.get('nama', ''))}'",
            f"'{escape_sql_string(row.get('role', ''))}'",
            f"'{escape_sql_string(row.get('jabatan', ''))}'",
            f"'{escape_sql_string(row.get('no_telp', ''))}'",
            f"'{escape_sql_string(row.get('email', ''))}'",
            f"'{escape_sql_string(row.get('entity', ''))}'",
            f"'{escape_sql_string(row.get('grup', ''))}'",
            f"'{escape_sql_string(row.get('rubrik', ''))}'",
            f"'{escape_sql_string(row.get('npp', ''))}'"
        ]
        
        # Replace 'nan' string with NULL
        values = [v.replace("'nan'", "NULL").replace("nan", "NULL") for v in values]
        rows_to_insert.append(f"({', '.join(values)})")
    
    # Join with comma and add semicolon at the end
    sql_statements.append(',\n'.join(rows_to_insert) + ';')
    return '\n'.join(sql_statements)

def generate_insert_statements_for_app_pic_map(df):
    """Generates INSERT statements for the 'app_pic_map' table."""
    sql_statements = []
    sql_statements.append('\n\n-- INSERT INTO dbo.app_pic_map')
    sql_statements.append('INSERT INTO [dbo].[app_pic_map] ([application_id], [note], [npp]) VALUES')
    
    # Map CSV columns to table columns
    # 'nama_aplikasi', 'nama_pic' columns are not in the table, so we ignore them.
    df_filtered = df[['application_id', 'note', 'npp']]

    rows_to_insert = []
    for _, row in df_filtered.iterrows():
        values = [
            f"'{escape_sql_string(row['application_id'])}'",
            f"'{escape_sql_string(row.get('note', ''))}'",
            f"'{escape_sql_string(row.get('npp', ''))}'"
        ]
        
        # Replace 'nan' string with NULL
        values = [v.replace("'nan'", "NULL").replace("nan", "NULL") for v in values]
        rows_to_insert.append(f"({', '.join(values)})")
    
    # Join with comma and add semicolon at the end
    sql_statements.append(',\n'.join(rows_to_insert) + ';')
    return '\n'.join(sql_statements)


def main():
    """Main function to orchestrate the CSV to SQL conversion."""
    try:
        print("Reading CSV files...")
        aplikasi_df = pd.read_csv('data/aplikasi.csv', encoding='utf-8')
        pic_df = pd.read_csv('data/pic.csv', encoding='utf-8')
        app_pic_relations_df = pd.read_csv('data/app_pic_relations.csv', encoding='utf-8')
        
        # Generate SQL for each table
        apps_sql = generate_insert_statements_for_apps(aplikasi_df)
        pics_sql = generate_insert_statements_for_pics(pic_df)
        app_pic_map_sql = generate_insert_statements_for_app_pic_map(app_pic_relations_df)

        # Combine all SQL statements
        full_sql_script = f"{apps_sql}\n\n{pics_sql}\n\n{app_pic_map_sql}"

        # Write to file
        with open(output_sql_file, 'w', encoding='utf-8') as f:
            f.write(full_sql_script)

        print(f"Success! The SQL script has been saved to '{output_sql_file}'")

    except FileNotFoundError as e:
        print(f"Error: One of the CSV files was not found. Please ensure all files are in the same directory.")
        print(f"Missing file: {e.filename}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()