import pandas as pd
import sqlite3
import os

def convert_csv_to_sql(csv_path, db_path):
    print(f"Reading {csv_path}...")
    
    # Load the CSV file
    # The file has traditional Chinese headers, and might have a specific encoding.
    # We'll try common encodings for Traditional Chinese if UTF-8 fails.
    try:
        df = pd.read_csv(csv_path, encoding='utf-8')
    except UnicodeDecodeError:
        df = pd.read_csv(csv_path, encoding='big5')

    # Define column mapping
    column_mapping = {
        '分區業務組別代碼': 'branch_code',
        '醫事機構代碼': 'facility_id',
        '權屬別名稱': 'ownership_type',
        '醫事機構名稱': 'name',
        '機構地址': 'address',
        '電話區域號碼': 'phone_area_code',
        '電話號碼': 'phone_number',
        '特約類別': 'contract_category',
        '型態別代碼': 'type_code',
        '醫事機構種類': 'facility_kind',
        '終止合約或歇業日期': 'termination_date',
        '原始合約起始日期': 'start_date'
    }

    # Rename columns
    df = df.rename(columns=column_mapping)

    # Establish connection to SQLite database
    print(f"Creating SQL database at {db_path}...")
    conn = sqlite3.connect(db_path)
    
    # Write to SQL
    # 'replace' will drop the table if it already exists
    df.to_sql('facilities', conn, if_exists='replace', index=False)
    
    # Close connection
    conn.close()
    print("Data extraction and conversion complete.")

if __name__ == "__main__":
    current_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(current_dir)
    csv_file = os.path.join(project_root, 'raw_data', '健保特約醫療院所名冊.csv')
    db_file = os.path.join(project_root, 'medical_facilities.db')
    
    if not os.path.exists(csv_file):
        print(f"Error: CSV file not found at {csv_file}")
    else:
        convert_csv_to_sql(csv_file, db_file)
